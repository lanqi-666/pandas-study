import pandas as pd
import numpy as np
df = pd.DataFrame({
    '姓名': ['张三', '李四', '王五', '赵六', '钱七'],
    '年龄': [25, None, 30, 35, np.nan],
    '分数': [85, 92, np.nan, 88, 90],
    '城市': ['北京', '上海', '广州', np.nan, '深圳']
})

s = pd.DataFrame([[1,2], [3,4], [4,5]], columns = ['Customers', 'age'], index = [8,9,10])
t = pd.DataFrame([[1,2], [3,2], [5,9]], index = [8, 9, 11])
r = pd.Series([1,2,4], index = ['a', 'b', 'c'])
w = pd.DataFrame([['name', 'abc', 'xyz'], ['wer', 'qwe', 'asd']])
s.to_csv('lanqi.csv', index = False)
t.to_excel('lanxiang.xlsx', index = False)
l = pd.read_excel('lanxiang.xlsx')
print(l)
o = pd.read_csv('D:\\python project\\stock\\factorValue_YF.csv')
print(o.head(3))
