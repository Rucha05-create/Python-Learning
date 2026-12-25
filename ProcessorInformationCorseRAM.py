import platform
import psutil

print("Processor : ",platform.processor())
print("Architecture : ",platform.machine())
print("Physical Course : ",psutil.cpu_count(logical=False))
print("Logical Course : ",psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()

print("Total RAM : ",RAM.total/(1024 ** 3),"GB")

HDD = psutil.disk_usage("/")
print("Total Disk Size : ",HDD.total/(1024 ** 3),"GB")
print("Used Disk Size : ",HDD.used/(1024 ** 3),"GB")
print("Free Disk Size : ",HDD.free/(1024 ** 3),"GB")


