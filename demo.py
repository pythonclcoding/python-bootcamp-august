# 
from multiprocessing import Process,Pool

# def task(name):
#     print(f"Processing {name}")

# if __name__ == "__main__": 
#     p1 = Process(target=task,args=("Task 1",))
#     p2 = Process(target=task,args=("Task 2",))


#     p1.start()
#     p2.start()
#     p1.join()
#     p2.join()

# def square(number):
#     return number * number


# if __name__ == "__main__": 
#     numbers = [1,2,3,4,5]
#     with Pool(processes=4) as pool:
#         results = pool.map(square,numbers)
#     print(results)
import asyncio 

# await
async def greet():
    print("Hello")
    
async def task1():
    print("Task1 started")
    
    await asyncio.sleep(2)
    
    print("Task1 finished")
async def task2():
    print("Task2 started")
    
    await asyncio.sleep(2)
    
    print("Task2 finished")
    
    
async def main():
    await asyncio.gather(greet(),task1(),task2())
    
    
asyncio.run(main())