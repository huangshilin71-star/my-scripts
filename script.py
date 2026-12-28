import datetime

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
print("脚本运行成功 ✅")
print("北京时间:", now.strftime("%Y-%m-%d %H:%M:%S"))
