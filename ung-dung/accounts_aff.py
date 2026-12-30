"""Per-user Windows credentials. No provider secrets cross the local web UI."""
import json
import os
import re
from pathlib import Path
from tempfile import NamedTemporaryFile


def location():
    return Path(os.environ.get('LOCALAPPDATA',Path.home()))/'MinMinAff'/'affiliate-v1.dat'


def load(file=None):
    file=file or location()
    if not file.is_file():
        return []
    try:
        import win32crypt
        _,raw=win32crypt.CryptUnprotectData(file.read_bytes(),None,None,None,1)
        data=json.loads(raw)
        if not isinstance(data,list):
            raise ValueError()
        return data
    except Exception:
        raise ValueError('Windows chưa mở được cấu hình Affiliate. Kiểm tra đúng tài khoản Windows và pywin32.') from None


def store(data,file=None):
    import win32crypt
    file=file or location()
    file.parent.mkdir(parents=True,exist_ok=True)
    raw=win32crypt.CryptProtectData(json.dumps(data).encode(),'MinMin Affiliate',None,None,None,1)
    with NamedTemporaryFile(dir=file.parent,delete=False) as f:
        f.write(raw)
    os.replace(f.name,file)


def launch():
    import tkinter as tk
    from tkinter import ttk, messagebox
    root=tk.Tk()
    root.title('MinMin Affiliate · Kết nối API')
    root.geometry('610x460')
    root.minsize(530,440)
    box=ttk.Frame(root,padding=21)
    box.pack(fill='both',expand=True)
    box.columnconfigure(1,weight=1)
    ttk.Label(box,text='Tài khoản Affiliate',font=('Segoe UI',15,'bold')).grid(row=0,column=0,columnspan=2,sticky='w')
    ttk.Label(box,text='Chỉ dùng thông tin API được cấp. Không nhập mật khẩu trình duyệt.').grid(row=1,column=0,columnspan=2,sticky='w',pady=(3,12))
    def label(text,n):
        ttk.Label(box,text=text).grid(row=n,column=0,sticky='w',padx=(0,18),pady=7)
    label('Sàn',2)
    site=ttk.Combobox(box,values=['shopee','tiktok'],state='readonly')
    site.grid(row=2,column=1,sticky='ew')
    site.current(0)
    label('Tên lưu trong báo cáo',3)
    name=ttk.Combobox(box)
    name.grid(row=3,column=1,sticky='ew')
    entries=[]
    for n,title in enumerate(['App ID / App Key','App Secret','Creator Access Token'],4):
        label(title,n)
        e=ttk.Entry(box,show='*')
        e.grid(row=n,column=1,sticky='ew')
        entries.append(e)
    auto=tk.BooleanVar()
    ttk.Checkbutton(box,text='Tự đọc đơn 7 ngày gần nhất mỗi giờ khi MinMin mở',variable=auto).grid(row=7,column=0,columnspan=2,sticky='w',pady=10)
    ttk.Label(box,text='Lưu bằng tài khoản Windows hiện tại. Chọn Đọc lại kho sau khi lưu.\nCập nhật cùng tên để thay khóa hoặc gia hạn token.').grid(row=8,column=0,columnspan=2,sticky='w')
    try:
        records=load()
    except ValueError as err:
        messagebox.showerror('MinMin',str(err))
        root.destroy()
        return

    def match(r):
        return r['site']==site.get() and r['account']==name.get().strip()

    def reset(event=None):
        for e in entries:
            e.config(state='normal')
            e.delete(0,'end')
        entries[-1].config(state='normal' if site.get()=='tiktok' else 'disabled')
        name['values']=[r['account'] for r in records if r['site']==site.get()]
        if not event or event.widget==site:
            name.set('')
        auto.set(next((r['auto'] for r in records if match(r)),False))

    def update(remove=False):
        alias=name.get().strip()
        if not re.fullmatch(r'[\w.-]{1,48}',alias) or alias.lower()=='kho':
            return messagebox.showerror('MinMin','Dùng tên riêng gồm chữ, số, gạch ngang, chấm hoặc gạch dưới. Tên kho được dành riêng.')
        old=next((r for r in records if match(r)),None)
        new=[r for r in records if not match(r)]
        if remove:
            if not old or not messagebox.askyesno('Ngắt kết nối','Xóa khóa của '+alias+' trên máy? Sổ đối soát vẫn được giữ.'):
                return
        else:
            app,secret,token=[e.get().strip() for e in entries]
            if old and not any([app,secret,token]):
                new.append(dict(old,auto=auto.get()))
            else:
                if not app or not secret or (site.get()=='tiktok' and not token):
                    return messagebox.showerror('MinMin','Thiếu thông tin API cho sàn đã chọn.')
                if old and not messagebox.askyesno('Cập nhật','Thay khóa đã lưu của '+alias+'?'):
                    return
                new.append(dict(site=site.get(),account=alias,app=app,secret=secret,token=token,auto=auto.get()))
        try:
            store(new)
        except Exception:
            return messagebox.showerror('MinMin','Không lưu được cấu hình. Kiểm tra quyền ghi và pywin32.')
        records[:]=new
        reset()
        messagebox.showinfo('MinMin','Đã ngắt kết nối.' if remove else 'Đã lưu tại máy. Cần đọc sàn thành công để xác minh quyền.')
    row=ttk.Frame(box)
    row.grid(row=9,column=0,columnspan=2,sticky='e',pady=18)
    for text,fn in [('Ngắt kết nối',lambda:update(True)),('Lưu',update),('Đóng',root.destroy)]:
        ttk.Button(row,text=text,command=fn).pack(side='left',padx=5)
    site.bind('<<ComboboxSelected>>',reset)
    name.bind('<<ComboboxSelected>>',reset)
    reset()
    root.mainloop()


if __name__=='__main__':
    launch()
