"""Unit and contract tests. Temporary files only, no live API calls."""
import csv,io,json,sqlite3,tempfile,unittest,os
from pathlib import Path
from unittest.mock import patch
import accounts_aff as vault
import commerce as c
import markets_api as api


class Checks(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder=Path(temp.name)
        self.conf={('shopee','a'):(['test','dummy','a'],False),
                   ('tiktok','b'):(['test','dummy','b','fixture'],True)}
        self.accounts=patch.object(api,'accounts',return_value=self.conf)
        self.accounts.start()
        self.addCleanup(self.accounts.stop)
        self.hook=patch.object(api,'post',side_effect=AssertionError('Unexpected network'))
        self.post=self.hook.start()
        self.addCleanup(self.hook.stop)

    def call(self, action, **kwargs):
        return c.handle(dict(action='shop.'+action,**kwargs),self.folder,self.folder)

    def ingest(self,*records):
        return self.call('import',kind='orders',csv=c.ORDER+'\n'+'\n'.join(records))

    def line(self,status='pending',final='',account='a',tag='F-THE',amount='100000'):
        return f'shopee,{account},0000000000000000001,CONV,2026-12-30,11111,{tag},{status},{amount},20000,12.5,,{final}'

    def test_partial_refund_and_paid_once(self):
        pending=self.line()
        self.assertEqual(self.ingest(pending,pending)['changed'],1)
        self.assertEqual(self.call('list')['orders'][0]['amount'],10000)
        self.assertEqual(self.ingest(pending)['repeated'],1)
        self.ingest(self.line('confirmed',9000))
        self.ingest(self.line('paid',8700))
        self.assertEqual(self.ingest(pending)['skipped'],1)
        self.assertEqual(self.ingest(self.line('confirmed',9000))['skipped'],1)
        self.assertEqual(self.call('list')['orders'][0]['amount'],8700)
        self.ingest(self.line('refunded',0))
        self.assertEqual(self.call('list')['orders'][0]['amount'],0)
        self.assertEqual(self.ingest(pending)['skipped'],1)

    def test_validation_rollback(self):
        for bad in [self.line('paid'),self.line('cancelled',10),self.line(amount=10),self.line('blah')]:
            with self.assertRaises(ValueError):
                self.ingest(self.line(),bad)
        with self.assertRaises(ValueError):
            self.ingest(self.line(),self.line('paid',900))
        self.assertFalse(self.call('list')['orders'])

    def test_accounts_and_exact_tag(self):
        db=sqlite3.connect(self.folder/'board.sqlite')
        db.execute('create table boards(body text)')
        db.execute('insert into boards values(?)',(json.dumps(dict(id='VIDEO-A',sub=['F-THE'],c='F01')),))
        db.commit()
        db.close()
        self.ingest(self.line(),self.line(account='b',tag='F-BL'))
        rows=self.call('list')['orders']
        self.assertEqual(len(rows),2)
        self.assertEqual({x['post'] for x in rows},{'F01 · VIDEO-A',''})
        self.assertTrue(all(x['ref'].startswith('000') for x in rows))

    def test_offer_csv(self):
        line='tiktok,b,1712345678901234567,Đồ bếp,Shop,98999,10,,200,4.5,https://shop.tiktok.com/view/product/1712345678901234567,,2026-12-26'
        self.call('import',kind='offers',csv=c.OFFER+'\n'+line)
        x=self.call('list')['offers'][0]
        self.assertEqual(x['fee'],9900)
        self.call('star',key=x['key'],on=True)
        self.assertTrue(self.call('list')['offers'][0]['star'])
        with self.assertRaises(ValueError):
            self.call('import',kind='offers',csv=c.OFFER+'\n'+line.replace('shop.tiktok.com','tiktok.com.example.org'))

    def test_tiktok_paging_and_rate(self):
        x=dict(id='1111111111111111111',title='Test',shop={'name':'Shop'},commission={'currency':'VND','amount':'35.550₫ - 50.000₫','rate':3555},
               sales_price={'currency':'VND','minimum_amount':'100000'})
        self.post.side_effect=[dict(products=[x],next_page_token='next'),dict(products=[dict(x,id='2222222222222222222')])]
        r=self.call('sync',site='tiktok',kind='offers',q='test',account='b')
        self.assertEqual(r['changed'],2)
        self.assertIn('page_token=next',self.post.call_args.args[0])
        prod=self.call('list')['offers'][0]
        self.assertEqual((prod['rate'],prod['fee']),(35.55,35550))
        self.assertNotIn('fixture',json.dumps(self.call('list')))

    def test_tiktok_auto_once(self):
        sku=dict(id='77',product_id='82',content_type='VIDEO',content_id='71',actual_commission={'amount':'₫12.500','currency':'VND'})
        record=dict(id='001',create_time=1700000000,status='SETTLED',skus=[sku])
        self.post.side_effect=[dict(orders=[record])]
        self.assertEqual(self.call('auto')['done'],1)
        self.assertEqual(self.call('auto')['done'],0)
        self.assertEqual(self.post.call_count,1)
        line=self.call('list')['orders'][0]
        self.assertEqual((line['state'],line['amount'],line['tag']),('confirmed',12500,'71'))

    def test_shopee_conversion_not_multiplied(self):
        item=dict(orderStatus='COMPLETED',items=[dict(itemId=51),dict(itemId=52)])
        conversion=dict(conversionId=320,purchaseTime=1700000000,utmContent='F-A',netCommission='25000.00',orders=[item,item])
        self.post.side_effect=[dict(conversionReport=dict(nodes=[conversion],pageInfo={'hasNextPage':False}))]
        self.call('sync',site='shopee',kind='orders',account='a',start='2024-01-01',end='2024-01-07')
        rows=self.call('list')['orders']
        self.assertEqual(len(rows),1)
        self.assertEqual((rows[0]['amount'],rows[0]['id'],rows[0]['state']),(25000,'','pending'))

    def test_shopee_search(self):
        x=dict(itemId=321,productName='Sản phẩm',commissionRate='0.2',commission='37600.00',priceMin=188000)
        self.post.side_effect=[dict(productOfferV2=dict(nodes=[x],pageInfo={'hasNextPage':False}))]
        self.call('sync',site='shopee',kind='offers',q='bếp',account='a')
        self.assertEqual(self.call('list')['offers'][0]['rate'],20)
        self.assertIn('SHA256',self.post.call_args.args[2]['Authorization'])

    def test_failure_writes_nothing(self):
        self.post.side_effect=[dict(orders=[],next_page_token='2'),ValueError('failed')]
        with self.assertRaises(ValueError):
            self.call('sync',site='tiktok',kind='orders',account='b',start='2024-01-01',end='2024-01-07')
        self.assertEqual(self.call('list')['orders'],[])
        with self.assertRaises(ValueError):
            self.call('sync',site='shopee',kind='offers',account='missing')
        with self.assertRaises(ValueError):
            api.money({'amount':'190','currency':'USD'})

    @unittest.skipUnless(os.name=='nt','Windows DPAPI')
    def test_vault(self):
        vaultfile=self.folder/'fixture.dat'
        data=[dict(secret='only-a-test-string')]
        vault.store(data,vaultfile)
        self.assertNotIn(b'only-a-test-string',vaultfile.read_bytes())
        self.assertEqual(vault.load(vaultfile),data)


if __name__=='__main__':
    unittest.main(verbosity=2)
