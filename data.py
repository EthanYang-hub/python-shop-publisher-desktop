import configparser

cfg = configparser.ConfigParser()
cfg.read('data/data.ini', encoding='utf-8-sig')


def get_val(key):
    return cfg.get('DEFAULT', key)


def set_val(key, val):
    cfg.set('DEFAULT', key, val)


def save_cfg():
    with open('data/data.ini', 'w', encoding='utf-8-sig') as f:
        cfg.write(f)
