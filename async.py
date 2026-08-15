# import asyncio, time

# async def task1():
#     print("task1 start")
#     await asyncio.sleep(3)
#     print("task1 end")


# async def task2():
#     print("task2 start")
#     await asyncio.sleep(3)
#     print("after waiting 3 seconds task2 end")
    
# async def main():
#     await asyncio.gather(task1(), task2());

# start_time=time.time()
# asyncio.run(main())
# end_time=time.time()
# print("total time", end_time - start_time)




import threading, time

def task1():
    print("task1 start")
    time.sleep(3)
    print("task1 end")


def task2():
    print("task2 start")
    time.sleep(3)
    print("after waiting 3 seconds task2 end")
    

start_time=time.time()
t1=threading.Thread(target=task1())
t2=threading.Thread(target=task2())

t1.start()
t2.start()

# t1.join()
# t2.join()


end_time=time.time()
print("total time", end_time - start_time)


