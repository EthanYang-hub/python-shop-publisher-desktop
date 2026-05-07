with open('data/一级类目.txt', mode='r', encoding='utf-8') as f:
    type1_list = f.read().split('\n')

with open('data/二级类目.txt', mode='r', encoding='utf-8') as f:
    type2_list = f.read().split('\n')

with open('data/三级类目.txt', mode='r', encoding='utf-8') as f:
    type3_list = f.read().split('\n')

with open('data/四级类目.txt', mode='r', encoding='utf-8') as f:
    type4_list = f.read().split('\n')


def get_goods_type(title: str):
    for type4 in type4_list:
        if title.find(type4) > -1:
            return type4
    for type3 in type3_list:
        if title.find(type3) > -1:
            return type3
    for type2 in type2_list:
        if title.find(type2) > -1:
            return type2
    for type1 in type1_list:
        if title.find(type1) > -1:
            return type1
    return ''


if __name__ == '__main__':
    type_name = get_goods_type('高级席梦思床')
    print(type_name)
