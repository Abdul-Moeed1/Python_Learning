import time
import asyncio

# def func1():
#     time.sleep(4)
#     print("Function 1 executed successfully")
# def func2():
#     time.sleep(4)
#     print("Function 2 executed ")
# def func3():
#     time.sleep(4)
#     print("Function 3 executed successfully")

# func1()
# func2()
# func3()



async def fetchItem(id:int , delay : float) -> str:
    await asyncio.sleep(delay)
    return f"item-[{id}]"

async def main() ->None :
    print("start")
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(fetchItem(1 ,5))
        task2 = tg.create_task(fetchItem(2 ,5))

    print(task1.result(), task2.result())
    print("end")

asyncio.run(main())