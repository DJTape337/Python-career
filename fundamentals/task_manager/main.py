from app import create_task

if __name__ == '__main__':
    t1 = create_task('first')
    t2 = create_task('second')
    t3 = create_task('third')
    print(t1, t2, t3)