import glob
import time

import requests
import simplejson as json
import os.path
import traceback

from urllib import parse

from playwright.sync_api import sync_playwright
import data
import re
import itertools
import typeSet

domain = os.getenv('SHOP_PUBLISHER_BACKEND_DOMAIN', 'localhost/ddmanager')
feiren_domain = os.getenv('SHOP_PUBLISHER_DATA_DOMAIN', 'localhost/feiren')

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'If-None-Natch': '',
    'If-Modified-Since': ''
}

with open('data/filter_words.txt', mode='r', encoding='utf-8') as f:
    kw_list = f.read().replace('，', ',').replace('\n', ',').split(',')


def get_shop_info(phone):
    playwright = sync_playwright().start()
    try:
        browser = playwright.chromium.launch(channel='chrome', headless=False, args=['--start-maximized',
                                                                                     '--disable-blink-features=AutomationControlled'])
        if os.path.exists(f'cache/{phone}.json'):
            context = browser.new_context(no_viewport=True, ignore_https_errors=True,
                                          storage_state=f'cache/{phone}.json')
        else:
            context = browser.new_context(no_viewport=True, ignore_https_errors=True)
        context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
        context.add_init_script(
            "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
        page = context.new_page()
        page.goto('https://fxg.jinritemai.com/login/common')
        page.wait_for_selector('//h1[@id="fxg-pc-header-title"]', timeout=60 * 60 * 1000)

        data_info = page.locator('//script[contains(text(),"__SSR_CONFIG_ECOM_FXG_ADMIN")]').text_content()
        data_info = data_info.replace('window["__SSR_CONFIG_ECOM_FXG_ADMIN"] =', '').replace(';', '').replace('\t',
                                                                                                              '').replace(
            '\n', '').replace('\\x3c', '<')
        js = json.loads(data_info)
        user = js['initialData']['fxg-admin']['userData']['user']
        shop_name = user['shop_name']
        account = user['mobile_charge']
        context.storage_state(path=f'cache/{account}.json')
        page.close()
        context.close()
        browser.close()
        return shop_name, account
    except:
        print(traceback.format_exc())
    finally:
        playwright.stop()
    return '', ''


def openShop(phone):
    try:
        playwright = sync_playwright().start()
        browser = playwright.chromium.launch(headless=False, args=['--start-maximized',
                                                                   '--disable-blink-features=AutomationControlled'])
        context = browser.new_context(no_viewport=True, ignore_https_errors=True,
                                      storage_state=f'cache/{phone}.json')
        # context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
        # context.add_init_script(
        #     "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
        page = context.new_page()
        page.goto('https://fxg.jinritemai.com/ffa/mshop/homepage/index', timeout=60 * 60 * 1000)
        page.wait_for_selector('//h1[@id="fxg-pc-header-title"]', timeout=60 * 60 * 1000)
        context.storage_state(path=f'cache/{phone}.json')
    except:
        print(traceback.format_exc())


def refresh_shop(phone):
    playwright = sync_playwright().start()
    try:
        browser = playwright.chromium.launch(channel='chrome', headless=True, args=['--start-maximized',
                                                                                    '--disable-blink-features=AutomationControlled'])
        context = browser.new_context(no_viewport=True, ignore_https_errors=True,
                                      storage_state=f'cache/{phone}.json')
        context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
        context.add_init_script(
            "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
        page = context.new_page()
        page.goto('https://fxg.jinritemai.com/ffa/mshop/homepage/index', timeout=60 * 60 * 1000)
        context.storage_state(path=f'cache/{phone}.json')
        page.close()
        context.close()
        browser.close()
    except:
        pass
    finally:
        playwright.stop()


def open_taobao():
    playwright = sync_playwright().start()
    try:
        browser = playwright.chromium.launch(channel='chrome', headless=False, args=['--start-maximized',
                                                                                     '--disable-blink-features=AutomationControlled'])
        if os.path.exists('cache/taobao.json'):
            context = browser.new_context(no_viewport=True, ignore_https_errors=True, storage_state='cache/taobao.json')
            page = context.new_page()
            page.goto('https://www.taobao.com/', timeout=60 * 60 * 1000)
        else:
            context = browser.new_context(no_viewport=True, ignore_https_errors=True)
            page = context.new_page()
            page.goto('https://login.taobao.com/member/login.jhtml', timeout=60 * 60 * 1000)
        context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
        context.add_init_script(
            "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
        page.wait_for_selector('//a[contains(@class,"site-nav-login-info-nick")]', timeout=60 * 60 * 1000)
        context.storage_state(path=f'cache/taobao.json')
        if not os.path.exists('cache/taobao.json'):
            page.goto('https://www.taobao.com/')
    except:
        print(traceback.format_exc())


# 废弃
def get_taobao_data(urls):
    playwright = sync_playwright().start()
    try:
        browser = playwright.chromium.launch(channel='chrome', headless=False, args=['--start-maximized',
                                                                                     '--disable-blink-features=AutomationControlled'])
        context = browser.new_context(no_viewport=True, ignore_https_errors=True, storage_state='cache/taobao.json')
        context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
        context.add_init_script(
            "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
        page = context.new_page()
        data_list = []
        for url in urls:
            print('taobao')
            with page.expect_response(
                    lambda response: 'mtop.taobao.detail.data.get' in response.url and '令牌' not in response.text()) as response_info:
                page.goto(url, timeout=60 * 60 * 1000)
            response = response_info.value
            res = response.text()
            # print(res)
            res = res.replace('mtopjsonp1(', '').replace('mtopjsonp2(', '').replace('mtopjsonp3(', '').replace(
                'mtopjsonp4(', '').replace('mtopjsonp5(', '').replace('mtopjsonp6(', '').replace('mtopjsonp7(',
                                                                                                 '').replace(
                'mtopjsonp8(', '').replace('mtopjsonp9(', '').replace('})',
                                                                      '') + '}'
            js = json.loads(res)
            # print(js)
            groupProps = js['data']['props']['groupProps']
            props = []
            for groupProp in groupProps:
                props = groupProp.get('基本信息')
                if props:
                    break
            mainimages = js['data']['item']['images']
            info = {
                'title': js['data']['item']['title'],
                'id': js['data']['item']['itemId'],
                'props': props,
                'mainimages': mainimages,
            }
            apiStack = js['data']['apiStack']
            esi = ''
            for item in apiStack:
                if item['name'] == 'esi':
                    esi = item['value']
                    break
            if esi:
                esijs = json.loads(esi)
                videos_source = esijs['global']['data']['item'].get('videos')
                videos = []
                if videos_source:
                    for video_s in videos_source:
                        vd = {
                            'url': video_s['url'],
                            'videoThumbnailURL': video_s['videoThumbnailURL'],
                        }
                        videos.append(vd)
                info['videos'] = videos
                info['price'] = esijs['global']['data']['priceSectionData']['price']['priceText']
            else:
                info['videos'] = []
                info['price'] = ''
            info['skuBase'] = js['data']['skuBase']
            info['skuCore'] = json.loads(js['data']['mockData'])['skuCore']['sku2info']
            with page.expect_response(
                    lambda response: 'mtop.taobao.detail.getdesc' in response.url and '令牌为空' not in response.text()) as response_info:
                page.goto(url, timeout=60 * 60 * 1000)
            response = response_info.value
            res = response.text()
            res = res.replace('\n', '').replace('\t', '').replace('mtopjsonp2(', '').replace('mtopjsonp3(', '').replace(
                '})', '') + '}'
            js = json.loads(res)
            detailimgs = []
            if js['data'].get('components'):
                componentData = js['data']['components'].get('componentData')
                if componentData:
                    for key, value in componentData.items():
                        if str(key).startswith('detail_pic'):
                            picUrl = value['model']['picUrl']
                            detailimgs.append(picUrl)
            info['detailimgs'] = detailimgs
            context.storage_state(path='cache/taobao.json')
            data_list.append(info)
        page.close()
        context.close()
        browser.close()
        return data_list
    except:
        print(traceback.format_exc())
    finally:
        playwright.stop()


def deductionsPoints(phone, cardCode, points):
    params = {
        'phone': phone,
        'cardCode': cardCode,
        'points': points,
    }
    try:
        res = requests.post(f'http://{domain}/api/ddmanager/deductionsPoints', params=params)
        if res.status_code == 200:
            js = res.json()
            if js.get('code') == 0:
                return True, js.get('data')
            else:
                return False, js.get('msg')
    except:
        print(traceback.format_exc())
    return False, '系统异常'


def updateCard(phone, cardCode):
    params = {
        'phone': phone,
        'cardCode': cardCode,
    }
    try:
        res = requests.post(f'http://{domain}/api/ddmanager/updateCard', params=params)
        if res.status_code == 200:
            js = res.json()
            if js.get('code') == 0:
                return True, js.get('data')
            else:
                return False, js.get('msg')
    except:
        print(traceback.format_exc())
    return False, '系统异常'


# 获取商品报文
def get_goods_content(goodsId, goodsType):
    content = get_content_by_db(goodsId, goodsType)
    if content:
        js = json.loads(content)
        return get_info_by_js(js, goodsType)
    else:
        js = get_content_by_feiren(goodsId, goodsType)
        if js:
            content = json.dumps(js)
            try:
                catName = js['item']['cat_name']
            except:
                catName = ''
            print('存数据库')
            save_goods_content(goodsId, goodsType, content, catName)
        return get_info_by_js(js, goodsType)


# 请求接口获取报文
def get_content_by_feiren(id, url_type):
    headers = {
        "Accept-Encoding": "gzip",
        "Connection": "close"
    }
    if url_type == '1688':
        key = str(data.get_val('key_1688')).strip()
        url = f'http://{feiren_domain}/api/tbapp2/get1688GoodsDetail?id={id}&key={key}'
    else:
        key = str(data.get_val('key_taobao')).strip()
        url = f'http://{feiren_domain}/api/tbapp2/getGoodsDetail?id={id}&key={key}'
    for i in range(2):
        try:
            res = requests.get(url, headers=headers)
        except:
            print(traceback.format_exc())
            time.sleep(1)
            continue
        if res.status_code != 200:
            print('异常11')
            time.sleep(1)
            continue
        js = res.json()
        if js.get('error_code') != '0000':
            print('异常22', js)
            time.sleep(1)
            continue
        return js
    return None


# 从数据库获取报文
def get_content_by_db(goodsId, goodsType):
    headers = {
        "Accept-Encoding": "gzip",
        "Connection": "close"
    }
    url = f'http://{domain}/api/goodsContent/getContent?goodsId={goodsId}&goodsType={goodsType}'
    for i in range(2):
        try:
            res = requests.get(url, headers=headers)
        except:
            print(traceback.format_exc())
            time.sleep(1)
            continue
        if res.status_code != 200:
            time.sleep(1)
            continue
        js = res.json()
        if js['code'] == 0:
            return js['data']
        else:
            return None
    return None


# 组装前端所需报文结构
def get_info_by_js(js, goodsType):
    if not js:
        return None
    # print(js)
    item = js['item']
    props = []
    for groupProp in item['props']:
        prop = {
            groupProp['name']: groupProp['value'],
        }
        props.append(prop)
    mainimages = []
    for imgs in item['item_imgs']:
        mainimages.append(imgs['url'])
    video = item['video']
    video_obj = {}
    if isinstance(video, list):
        if video:
            video_obj = video[0]
    else:
        video_obj = video
    info = {
        'goodsType': goodsType,
        'title': item['title'],
        'id': str(item['num_iid']),
        'props': props,
        'mainimages': mainimages,
        'videos': [video_obj],
        'price': item['price'],
        'detailimgs': item['desc_img'],
        'skus': item['skus'].get('sku'),
        'sku_props': item['props_list'],
        'props_img': item['props_img'],
        'seller': item['nick'],
        'num': item['num'],
        'sales': item['sales'],
        'cat_name': item['cat_name'],
    }
    if info.get('skus'):
        skus = info.get('skus')
        min_price = 0
        max_price = 0
        for i in range(len(skus)):
            sku = skus[i]
            if i == 0:
                min_price = sku.get('price')
                max_price = sku.get('price')
                continue
            if sku.get('price') < min_price:
                min_price = sku.get('price')
            if sku.get('price') > max_price:
                max_price = sku.get('price')
        info['price'] = f'{min_price}-{max_price}'
    if info['cat_name'] is None or info['cat_name'] == '':
        info['cat_name'] = typeSet.get_goods_type(info['title'])
    return info


# 把接口获取的报文保存到数据库
def save_goods_content(goodsId, goodsType, content, catName):
    headers = {
        "Accept-Encoding": "gzip",
        "Connection": "close"
    }
    url = f'http://{domain}/api/goodsContent/addContent'
    params = {
        'goodsId': goodsId,
        'goodsType': goodsType,
        'content': content,
        'catName': catName
    }
    # print(params)
    for i in range(2):
        try:
            res = requests.post(url, headers=headers, data=params)
        except:
            print(traceback.format_exc())
            time.sleep(1)
            continue
        if res.status_code != 200:
            print('存库异常', res.status_code)
            time.sleep(1)
            continue
        js = res.json()
        # print(js)
        if js['code'] == 0:
            return
        else:
            return


def save_tb_upload_record(goodsId, goodsType):
    headers = {
        "Accept-Encoding": "gzip",
        "Connection": "close"
    }
    url = f'http://{domain}/api/goodsContent/addRecords'
    params = {
        'goodsId': goodsId,
        'goodsType': goodsType,
    }
    # print(params)
    for i in range(2):
        try:
            res = requests.post(url, headers=headers, data=params)
        except:
            print(traceback.format_exc())
            time.sleep(1)
            continue
        if res.status_code != 200:
            print('存库异常', res.status_code)
            time.sleep(1)
            continue
        js = res.json()
        # print(js)
        if js['code'] == 0:
            return
        else:
            return


# 更新类目
def save_tb_cat_name(goodsId, goodsType, catName):
    headers = {
        "Accept-Encoding": "gzip",
        "Connection": "close"
    }
    url = f'http://{domain}/api/goodsContent/updateCatName'
    params = {
        'goodsId': goodsId,
        'goodsType': goodsType,
        'catName': catName,
    }
    # print(params)
    for i in range(2):
        try:
            res = requests.post(url, headers=headers, data=params)
        except:
            print(traceback.format_exc())
            time.sleep(1)
            continue
        if res.status_code != 200:
            print('存库异常', res.status_code)
            time.sleep(1)
            continue
        js = res.json()
        # print(js)
        if js['code'] == 0:
            return
        else:
            return


from PIL import Image


# 图片裁剪成1:1
def handleImg1_1(dir):
    # 打开原始图像文件
    image = Image.open(dir)
    # 获取原始图像的大小
    width, height = image.size
    if width == height:
        return
    # 计算新图像的大小，确保宽度等于高度
    new_size = (min(width, height), min(width, height))
    # 调整图像大小并创建新图像对象
    resized_image = image.resize(new_size)
    # 保存修改后的图像到指定路径
    resized_image.save(dir)


def downloadFile(url: str, resize=False):
    if not url:
        return ''
    if not url.startswith('http'):
        url = 'https:' + url
    filename = os.path.basename(url)
    if filename.find('?') > -1:
        filename = filename.split('?')[0]
    for i in range(3):
        try:
            res = requests.get(url, headers=headers, timeout=60)
            if res.status_code == 200:
                with open(f'temp/{filename}', mode='wb') as f:
                    f.write(res.content)
                if resize and not filename.endswith('.mp4'):
                    handleImg1_1(f'temp/{filename}')
                return f'temp/{filename}'
        except:
            print(traceback.format_exc())
        time.sleep(1)
    return ''


def upload_goods_start(phone):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False, args=['--start-maximized',
                                                               '--disable-blink-features=AutomationControlled'])
    context = browser.new_context(no_viewport=True, ignore_https_errors=True, storage_state=f'cache/{phone}.json')
    context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
    context.add_init_script(
        "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
    page1 = context.new_page()
    return playwright, browser, context, page1


# 按模版填充
def handledata_by_template(data, template_data):
    title = f'{template_data["title_prefix"].strip()}{data["title"]}{template_data["title_suffix"].strip()}'
    if template_data['del_title_brand']:
        for prop in data['props']:
            brand = prop.get('品牌')
            if brand:
                title = title.replace(brand, '')
                break
    if template_data['del_title_null']:
        title = title.strip().replace(' ', '')

    if template_data['del_title_number']:
        title = re.sub(r'\d+', '', title)
    if template_data['del_title_letter']:
        title = re.sub(r'[a-zA-Z]', '', title)
    if template_data['del_title_bracket']:
        title = re.sub(r'【[^()]*】', '', title)
    data['title'] = title

    skus = data['skus']
    for sku in skus:
        quantity = sku['quantity']
        if template_data['inventory_type'] != '跟随上家':
            sku['quantity'] = int(template_data['inventory_custom_num'])
        else:
            if quantity < 0:
                sku['quantity'] = 0
    if len(data['mainimages']) < 3:
        main_img_num = int(template_data['supplementary_img_num'])
        need_num = main_img_num - len(data['mainimages'])
        props_img = data['props_img']
        idx = 0
        if props_img:
            for key, val in props_img.items():
                idx += 1
                data['mainimages'].append(val)
                if idx >= need_num:
                    break
    return data


# 按模版过滤
def filterData(template_data, data):
    if template_data['filter_no_free_shipping']:
        pass
    if template_data['filter_violation']:
        pass
    if template_data['filter_non_sku']:
        if not data.get('skus'):
            info = {
                'goods_id': data['id'],
                'state': '失败(模版过滤无Sku)',
            }
            return info
    if template_data['spring_checkBox']:
        pass
    if template_data['summer_checkBox']:
        pass
    if template_data['autumn_checkBox']:
        pass
    if template_data['winter_checkBox']:
        pass
    if template_data['filter_cat']:
        cat_list = template_data['filter_cat'].split('\n')
        for cat in cat_list:
            if cat == data.get('cat_name'):
                info = {
                    'goods_id': data['id'],
                    'state': '失败(模版类目过滤)',
                }
                return info
    if template_data['filter_brand']:
        brand_list = template_data['filter_brand'].split('\n')
        for brand in brand_list:
            for prop in data['props']:
                if prop.get('品牌') and prop.get('品牌') == brand:
                    info = {
                        'goods_id': data['id'],
                        'state': '失败(模版品牌过滤)',
                    }
                    return info
    if template_data['filter_shop']:
        shop_list = template_data['filter_shop'].split('\n')
        for shop in shop_list:
            if shop == data.get('seller'):
                info = {
                    'goods_id': data['id'],
                    'state': '失败(模版店铺过滤)',
                }
                return info
    if template_data['filter_title']:
        title_list = template_data['filter_title'].split('\n')
        for title in title_list:
            if title == data.get('title'):
                info = {
                    'goods_id': data['id'],
                    'state': '失败(模版标题过滤)',
                }
                return info
    if template_data['filter_desc']:
        pass
    if template_data['filter_sku']:
        sku_list = template_data['filter_sku'].split('\n')
        for sku in sku_list:
            for key, val in data.get('sku_props').items():
                if val.find(sku) > -1:
                    info = {
                        'goods_id': data['id'],
                        'state': '失败(模版SKU过滤)',
                    }
                    return info
    prices = str(data.get('price')).split('-')
    if len(prices) > 1:
        if float(prices[0]) < float(template_data['filter_price_min']) or float(prices[1]) > float(
                template_data['filter_price_max']):
            info = {
                'goods_id': data['id'],
                'state': '失败(模版价格过滤)',
            }
            return info
    else:
        if float(prices[0]) < float(template_data['filter_price_min']) or float(prices[0]) > float(
                template_data['filter_price_max']):
            info = {
                'goods_id': data['id'],
                'state': '失败(模版价格过滤)',
            }
            return info
    if data.get('num') < int(template_data['filter_quantity']):
        info = {
            'goods_id': data['id'],
            'state': '失败(模版库存过滤)',
        }
        return info
    new_skus = []
    for sku in data.get('skus'):
        if float(sku['price']) > float(template_data['filter_sku_price_min']) and float(sku['price']) < float(
                template_data['filter_sku_price_max']) and sku['quantity'] >= int(template_data['filter_inventory']):
            new_skus.append(sku)
    data['skus'] = new_skus
    if data['sales'] < int(template_data['filter_sales']):
        info = {
            'goods_id': data['id'],
            'state': '失败(模版销量过滤)',
        }
        return info
    imgs = data.get('detailimgs')
    if len(imgs) < int(template_data['filter_desc_imgs']):
        info = {
            'goods_id': data['id'],
            'state': '失败(模版详情图数量过滤)',
        }
        return info
    title_letters = re.findall('[a-zA-Z]', data.get('title'))
    if len(title_letters) > int(template_data['filter_title_letters']):
        info = {
            'goods_id': data['id'],
            'state': '失败(模版标题字母数量过滤)',
        }
        return info
    if len(data.get('title')) < int(template_data['filter_title_words_count']):
        info = {
            'goods_id': data['id'],
            'state': '失败(模版标题字数过滤)',
        }
        return info
    if template_data['filter_violation']:
        title = data.get('title')
        for kw in kw_list:
            kw = kw.strip()
            if kw and title.find(kw) > -1:
                info = {
                    'goods_id': data['id'],
                    'state': '失败(模版违规词过滤)',
                }
                return info
    # sku价格
    if template_data['min_sku_formula']:
        min_price_sku_id = ''
        min_price = -1
        for sku in data['skus']:
            if min_price == -1:
                min_price = sku['price']
                min_price_sku_id = sku['sku_id']
            elif min_price > sku['price']:
                min_price = sku['price']
                min_price_sku_id = sku['sku_id']
        new_skus = []
        for sku in data['skus']:
            sku['isMin'] = sku['sku_id'] == min_price_sku_id
            new_skus.append(sku)
        data['skus'] = new_skus
    return None


# 上传商品到抖店
def upload_goods_run(page1, data, template_data):
    try:
        info = filterData(template_data, data)
        if info:
            return info
        data = handledata_by_template(data, template_data)
        # print(data)
        page1.goto('https://fxg.jinritemai.com/ffa/g/create', timeout=60 * 60 * 1000)
        time.sleep(3)
        if page1.locator('//span[text()="重新发布"]/../..').is_visible():
            page1.locator('//span[text()="重新发布"]/../..').click()
        print('开始上传主图图片')
        # 上传主图图片
        page1.wait_for_selector('//div[contains(text(),"上传主图")]|//span[contains(text(),"上传辅助图")]',
                                timeout=60 * 60 * 1000)
        img_items = page1.locator('//div[contains(text(),"上传主图")]|//span[contains(text(),"上传辅助图")]').all()
        for img_item in img_items:
            img_bounding = img_item.bounding_box()
            page1.mouse.move(img_bounding.get('x'), img_bounding.get('y'))
            time.sleep(0.3)
        mainimages = data['mainimages']
        for img in mainimages:
            filename = downloadFile(img, resize=True)
            if filename.endswith('jpg') or filename.endswith('jpeg') or filename.endswith('png'):
                while True:
                    try:
                        page1.locator(
                            '//div[text()="本地上传"]/preceding-sibling::input[@type="file"]').first.set_input_files(
                            filename, timeout=2 * 1000)
                        break
                    except:
                        page1.wait_for_selector('//div[contains(text(),"上传主图")]|//span[contains(text(),"上传辅助图")]',
                                                timeout=60 * 60 * 1000)
                        img_items = page1.locator(
                            '//div[contains(text(),"上传主图")]|//span[contains(text(),"上传辅助图")]').all()
                        for img_item in img_items:
                            img_bounding = img_item.bounding_box()
                            page1.mouse.move(img_bounding.get('x'), img_bounding.get('y'))
                            time.sleep(0.3)
                idx = 0
                while True:
                    if not page1.locator('//div[contains(text(),"上传中")]').is_visible():
                        idx += 1
                    if idx >= 5:
                        break
                    time.sleep(0.3)
        aiimgs = page1.locator('//div[text()="AI智能做主图"]/..').all()
        if aiimgs:
            for i in range(len(aiimgs) - 1, -1, -1):
                aiimg = aiimgs[i]
                while aiimg.locator('//span[text()="退出编辑"]/..').is_visible():
                    aiimg.locator('//span[text()="退出编辑"]/..').click()
                    if page1.locator('//div[text()="退出后仅自动上传已选图片"]').is_visible():
                        page1.click(
                            '//div[text()="退出后仅自动上传已选图片"]/../../../following-sibling::div/button/span[text()="确定"]/..')
        print('开始选择类目')

        # 选择类目
        if data.get('cat_name'):
            page1.locator('//input[@placeholder="请输入商品名/类目关键词搜索"]').fill(data.get('cat_name'))
            page1.wait_for_selector('//div[@class="index_resultItem__1IU9_"]')
            cat_items = page1.locator('//div[@class="index_resultItem__1IU9_"]').all()
            search_flag = False
            for cat_item in cat_items:
                kw_items = cat_item.locator('span').all()
                for kw_item in kw_items:
                    if kw_item.text_content() == data.get('cat_name'):
                        cat_item.click()
                        search_flag = True
                        break
                if search_flag:
                    break
            if not search_flag:
                info = {
                    'goods_id': data['id'],
                    'state': '失败(未找到所需类目)',
                }
                return info
            time.sleep(0.3)
            if page1.locator('//div[contains(text(),"当前类目未开通，如需创建商品，请前往资质中心开通资质")]').is_visible():
                info = {
                    'goods_id': data['id'],
                    'state': '失败(当前类目未开通，如需创建商品，请前往资质中心开通资质)',
                }
                return info
        try:
            page1.click('//span[text()="下一步"]/..', timeout=7000)
        except:
            if page1.locator('//span[contains(@class,"ecom-g-modal-confirm-title")]').is_visible():
                msg = page1.locator('//span[contains(@class,"ecom-g-modal-confirm-title")]').text_content()
            else:
                msg = '类目未开通'
            info = {
                'goods_id': data['id'],
                'state': f'失败({msg})',
            }
            return info
        for i in range(5):
            zdls = page1.locator('//span[text()="知道了"]/..').all()
            if len(zdls) > 0:
                for zdl in zdls:
                    try:
                        zdl.click(timeout=1000)
                    except:
                        pass
            time.sleep(0.2)
        try:
            page1.locator('//input[@dropdownclassname="auto-dropdown-id-商品标题"]').fill(data['title'])
        except:
            errs = page1.locator('//div[contains(text(),"长宽比需为1:1")]').all()
            if errs:
                info = {
                    'goods_id': data['id'],
                    'state': '失败(主图长宽比需为1:1)',
                }
                return info

        while True:
            try:
                page1.locator('//span[text()="一键智能推荐"]/..').click(timeout=1000)
                if page1.locator('//span[contains(text(),"展开更多")]').is_visible():
                    page1.locator('//span[contains(text(),"展开更多")]').click(timeout=1000)
                break
            except:
                zdls = page1.locator('//span[text()="知道了"]/..').all()
                if len(zdls) > 0:
                    for zdl in zdls:
                        try:
                            zdl.click(timeout=1000)
                        except:
                            pass

        print('开始属性')
        # 属性
        props = data['props']
        for item in props:
            key = next(iter(item))
            value = item[key]
            if page1.locator(f'//div[@attr-field-id="{key}"]//input').is_visible():
                for i in range(100):
                    try:
                        page1.locator(f'//div[@attr-field-id="{key}"]//input').focus()
                        page1.locator(f'//div[@attr-field-id="{key}"]//input').fill(value, timeout=1000)
                        break
                    except:
                        print(key, value)
                        time.sleep(0.1)
                        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
                        page1.mouse.wheel(0, 300)
                time.sleep(0.2)
                sub_items = page1.locator(f'//*[contains(text(),"{value}")]').all()
                for sub_item in sub_items:
                    try:
                        sub_item.click(timeout=1000)
                    except:
                        pass

        # # 3:4图片
        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
        page1.mouse.wheel(0, 300)
        # imgs_34=page1.locator('//div[contains(@class,"styles_mainImg__3Kags goods-publish-highlight-group")]//div[contains(text(),"上传主图")]|//div[contains(@class,"styles_mainImg__3Kags goods-publish-highlight-group")]//span[contains(text(),"上传辅助图")]').all()
        # for img_item in imgs_34:
        #     img_bounding = img_item.bounding_box()
        #     page1.mouse.move(img_bounding.get('x'), img_bounding.get('y'))
        #     time.sleep(0.3)
        #
        # for img in imgs:
        #     page1.locator(
        #         '//div[text()="本地上传"]/preceding-sibling::input[@type="file"]').first.set_input_files(
        #         rf'C:\Users\Administrator\Desktop\{img}')
        #     idx = 0
        #     while True:
        #         if not page1.locator('//div[contains(text(),"上传中")]').is_visible():
        #             idx += 1
        #             print(img, idx)
        #         if idx >= 5:
        #             break
        #         time.sleep(0.2)
        print('开始视频')
        # 视频
        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
        page1.mouse.wheel(0, 400)
        videos = data.get('videos')
        if videos:
            v_url = videos[0].get('url')
            filename = downloadFile(v_url)
            if filename:
                for i in range(100):
                    try:
                        video_xy = page1.locator(
                            '//div[text()="主图视频"]').bounding_box()
                        page1.mouse.move(video_xy.get('x'), video_xy.get('y'))
                        time.sleep(0.3)
                        page1.locator('//input[@accept=".mp4"]').set_input_files(filename, timeout=10000)
                        break
                    except:
                        print('视频异常')
                        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
                        page1.mouse.wheel(0, 400)
                        time.sleep(0.1)
        # 白底图
        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
        page1.mouse.wheel(0, 400)

        # white_img_xy=page1.locator(
        #     '//div[text()="上传白底图"]').bounding_box()
        # page1.mouse.move(white_img_xy.get('x'), white_img_xy.get('y'))
        # time.sleep(0.3)
        # page1.locator('//div[contains(@data-b-relation-ship,"图文信息_白底图_操作按钮")]//input[@type="file"]').set_input_files(rf'C:\Users\Administrator\Desktop\xx.jpg')
        print('开始详情图')
        # 详情图
        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
        page1.mouse.wheel(0, 100)
        time.sleep(0.2)
        desc_imgs = []
        for i in range(100):
            try:
                desc_upload = page1.locator(
                    '//div[text()="详情编辑"]/../following-sibling::div//span[text()="上传图片"]').bounding_box()
                page1.mouse.move(desc_upload.get('x') + 5, desc_upload.get('y') + 5)
                if i == 0:
                    imgs = data.get('detailimgs')
                    for img in imgs:
                        filename = downloadFile(img)
                        if filename.endswith('jpg') or filename.endswith('jpeg') or filename.endswith('png'):
                            desc_imgs.append(filename)
                if desc_imgs:
                    page1.locator(
                        '//div[contains(@data-b-relation-ship,"图文信息_商品详情_操作按钮")]//input[@type="file"]').set_input_files(
                        desc_imgs)
                print('详情111')
                break
            except:
                print('详情异常')
                time.sleep(0.1)
                page1.locator('//div[@id="goodsEditScrollContainer"]').click()
                page1.mouse.wheel(0, 300)
                pass
        print('详情结束')
        time.sleep(0.2)
        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
        page1.mouse.wheel(0, 300)
        print('开始sku')
        # =========sku=============
        sys_specs = page1.locator('//div[@attr-field-id="商品规格"]//span[text()="规格名"]').all()
        if len(sys_specs) > 0:
            info = {
                'goods_id': data['id'],
                'state': '失败(规格无法匹配)',
            }
            return info
        props_list = data.get('sku_props')
        props_obj = {}
        if props_list:
            for key, val in props_list.items():
                val_arr = val.split(':')
                prop_obj = props_obj.get(val_arr[0])
                if not prop_obj:
                    prop_obj = {}
                prop_obj[val_arr[1]] = key
                props_obj[val_arr[0]] = prop_obj
        if len(props_obj.items()) > 3:
            info = {
                'goods_id': data['id'],
                'state': '失败(商品规格个数超过3个)',
            }
            return info
        # 重新排序，将有图片的放最前面
        props_obj_sorted = {}
        if len(props_obj.items()) > 0:
            img_key = ''
            for key, val in props_obj.items():
                for key1, val1 in val.items():
                    prop_img_url = get_prop_img(data, val1)
                    if prop_img_url:
                        props_obj_sorted[key] = val
                        img_key = key
                        # print(img_key, props_obj_sorted)
                        break
                if img_key:
                    break
            for key, val in props_obj.items():
                if key != img_key:
                    props_obj_sorted[key] = val
        # print(props_obj)
        # print(props_obj_sorted)
        if len(props_obj_sorted.items()) > 0:
            ct = 1
            for key, val in props_obj_sorted.items():
                page1.locator('//div[@attr-field-id="商品规格"]//span[text()="添加规格"]/..').click()
                time.sleep(0.2)
                page1.locator(
                    '//div[@attr-field-id="商品规格"]//div[contains(@attr-field-id,"spec_detail")]//span[@class="ecom-g-select-selection-placeholder"]/..').click()
                time.sleep(0.2)
                # specnames = page1.locator(
                #     f'//div[contains(@data-b-relation-ship,"价格库存_商品规格_spec_detail_{ct}")]//div[contains(@class,"ecom-g-select-item ecom-g-select-item-option")]').all()
                specnames = page1.locator(
                    f'//div[contains(@data-b-relation-ship,"价格库存_商品规格")]//div[contains(@class,"ecom-g-select-item ecom-g-select-item-option")]').all()
                searched = False
                for specname in specnames:
                    if specname.get_attribute('title') == key:
                        searched = True
                        specname.click()
                        break
                if not searched:
                    # page1.locator(
                    #     f'//div[contains(@data-b-relation-ship,"价格库存_商品规格_spec_detail_{ct}")]//div[contains(@class,"styles_addSKUName")]/span').click()
                    # time.sleep(0.2)
                    # page1.locator(
                    #     f'//div[contains(@data-b-relation-ship,"价格库存_商品规格_spec_detail_{ct}")]//div[contains(@class,"styles_addSKUName")]//input').fill(
                    #     key)
                    # page1.locator(
                    #     f'//div[contains(@data-b-relation-ship,"价格库存_商品规格_spec_detail_{ct}")]//div[contains(@class,"styles_addSKUName")]//span[@alt="确认"]').click()

                    page1.locator(
                        f'//div[contains(@data-b-relation-ship,"价格库存_商品规格")]//div[contains(@class,"styles_addSKUName")]/span').click()
                    time.sleep(0.2)
                    page1.locator(
                        f'//div[contains(@data-b-relation-ship,"价格库存_商品规格")]//div[contains(@class,"styles_addSKUName")]//input').fill(
                        key)
                    page1.locator(
                        f'//div[contains(@data-b-relation-ship,"价格库存_商品规格")]//div[contains(@class,"styles_addSKUName")]//span[@alt="确认"]').click()
                idx = 0
                for key1, val1 in val.items():
                    gg_val = page1.locator(
                        '//div[@attr-field-id="商品规格"]//input[(@placeholder="请输入规格值" or @placeholder="自定义规格值") and (@value="")]').all()
                    gg_val[-1].fill(
                        key1)
                    page1.locator(
                        '//div[@attr-field-id="商品规格"]//input[(@placeholder="请输入规格值" or @placeholder="自定义规格值") ]').all()[
                        -1].press(
                        "Enter")
                    time.sleep(0.2)
                    prop_img_url = get_prop_img(data, val1)
                    # print(key, key1, prop_img_url)
                    if prop_img_url:
                        prop_img_dir = downloadFile(prop_img_url, resize=True)
                        if idx == 0:
                            page1.locator('//div[@attr-field-id="商品规格"]//div[@data-kora="添加规格图片"]/button').click()
                            time.sleep(0.2)
                        for i in range(10):
                            try:
                                spec_img_up_btn = page1.locator(
                                    '//div[@attr-field-id="商品规格"]//div[contains(@class,"upload_text") and text()="0/1"]').all()[
                                    -1].bounding_box()
                                page1.mouse.move(spec_img_up_btn.get('x'), spec_img_up_btn.get('y'))
                                time.sleep(0.2)
                                # print(key, key1, prop_img_dir)
                                page1.locator(
                                    '//div[contains(@data-b-relation-ship,"价格库存_商品规格_操作按钮")]//input[@type="file"]').set_input_files(
                                    prop_img_dir, timeout=5000)
                                time.sleep(0.2)
                                break
                            except:
                                page1.locator('//div[@id="goodsEditScrollContainer"]').click()
                                page1.mouse.wheel(0, 300)
                                time.sleep(0.2)
                        # print('一轮结束')
                        idx += 1
                ct += 1
                page1.locator('//div[@id="goodsEditScrollContainer"]').click()
                page1.mouse.wheel(0, 200)
            ct = len(props_obj_sorted.items())
            th_list = page1.locator('//div[@attr-field-id="价格与库存"]//table/thead/tr/th').all()
            rows = page1.locator('//div[@attr-field-id="价格与库存"]//table/tbody/tr[not(@aria-hidden)]').all()
            record_key = []
            for row in rows:
                tds = row.locator('//td').all()
                keys = []
                for i in range(ct):
                    try:
                        if tds[-2].get_attribute('class').find('attr-column-field_preview') > -1:
                            row_key = tds[i - ct - 7].text_content()
                        else:
                            row_key = tds[i - ct - 6].text_content()
                        try:
                            record_key[i] = row_key
                        except:
                            record_key.append(row_key)
                    except:
                        row_key = record_key[i]
                    key = th_list[i].text_content() + ':' + row_key
                    keys.append(getPropsKey(key, props_list))
                result = []
                permutations = list(itertools.permutations(keys))
                for perm in permutations:
                    # 将排列转换为字符串并添加到结果集中
                    string = ''.join([str(x) + ';' for x in perm])
                    result.append(string)
                price = ''
                quantity = 0
                for sk in result:
                    price, quantity = getSku(sk, data, template_data)
                    if price:
                        break
                if not price:
                    price = data.get('price').split('-')[0]
                if tds[-2].get_attribute('class').find('attr-column-field_preview') > -1:
                    try:
                        tds[-7].locator('//input').first.fill(price, timeout=2000)
                    except:
                        pass
                    try:
                        tds[-6].locator('//input').first.fill(str(quantity), timeout=2000)
                    except:
                        pass
                else:
                    try:
                        tds[-6].locator('//input').first.fill(price, timeout=2000)
                    except:
                        pass
                    try:
                        tds[-5].locator('//input').first.fill(str(quantity), timeout=2000)
                    except:
                        pass

        # =========sku=============

        # time.sleep(24 * 60 * 60)
        # try:
        #     priceText = ''
        #     quantity = 0
        #     if data['skus']:
        #         priceText = data['skus'][0].get('price')
        #         quantity = data['skus'][0].get('quantity')
        #     page1.mouse.wheel(0, 500)
        #     tds = page1.locator(
        #         '//*[@id="full-screen-card"]//tbody//tr[contains(@class,"ecom-g-table-row")]').first.locator(
        #         '//td').all()
        #     tds[0].locator('//input[@class="ecom-g-input-number-input"]').fill(str(priceText))
        #     tds[1].locator('//input[@class="ecom-g-input-number-input"]').fill(str(quantity))
        # except:
        #     pass
        print('开始下单减库存')
        page1.locator('//div[@id="goodsEditScrollContainer"]').click()
        page1.mouse.wheel(0, 200)
        if template_data['sub_inventory_type'] == '下单减库存':
            page1.locator('//div[@attr-field-id="订单库存计数"]//input[@type="radio" and @value="1"]').click()
        else:
            page1.locator('//div[@attr-field-id="订单库存计数"]//input[@type="radio" and @value="2"]').click()

        page1.locator(
            '//div[@attr-field-id="运费模板"]//div[contains(@class,"ecom-g-select ecom-g-select-single ecom-g-select-show-arrow")]').click()
        page1.locator('//div[text()="包邮"]').click()
        state = ''
        print('开始发布商品')
        for i in range(3):
            page1.click('//span[text()="发布商品"]/..')
            time.sleep(2)
            if page1.locator('//div[text()="继续发布"]/../..').is_visible():
                page1.locator('//div[text()="继续发布"]/../..').click()
            errs = page1.locator('//div[text()="错误提示"]/../following-sibling::span').all()
            if errs and i < 2:
                time.sleep(1)
                continue
            if errs:
                state = '失败('
                for err in errs:
                    state += err.text_content() + ','
                state += ')'
            else:
                state = '成功'
            while state == '成功':
                if page1.locator('//div[text()="商品提交成功，继续发布商品视频，分享到抖音"]').is_visible():
                    break
            if state == '成功':
                break
            time.sleep(1)
        info = {
            'goods_id': data['id'],
            'state': state,
        }
        return info
    except:
        print(traceback.format_exc())
        info = {
            'goods_id': data['id'],
            'state': '失败(程序异常)',
        }
        return info
    # while True:
    #     if page1.locator('//div[text()="商品提交成功，继续发布商品视频，分享到抖音"]').is_visible():
    #         info = {
    #             'goods_id': data['id'],
    #             'state': '成功',
    #         }
    #         return info
    #     time.sleep(1)


# 根据模版处理价格
def handelPriceByTemplate(price, orginal_price, isMin, template_data):
    if template_data['min_sku_formula']:
        # if isMin:
        base_price = float(orginal_price) if template_data['min_sku_price_type'] == '一口价' else float(price)
        res_price = base_price * float(template_data['min_sku_price_multiple']) + float(
            template_data['min_sku_add_price']) - float(template_data['min_sku_sub_price'])
        if template_data['min_sku_result_keep'] == '保留分':
            return str(round(res_price, 2))
        elif template_data['min_sku_result_keep'] == '保留角':
            return str(round(res_price, 1))
        else:
            return str(round(res_price, 0))
        # else:
        #     if float(price) >= float(template_data['price_0_formula']) and (
        #             not template_data['price_x_show'] or (template_data['price_x_show'] and float(price) < float(
        #             template_data['price_x_formula']))):
        #         base_price = float(orginal_price) if template_data['price_0_price_type'] == '一口价' else float(price)
        #         res_price = base_price * float(template_data['price_0_price_multiple']) + float(
        #             template_data['price_0_add_price']) - float(template_data['price_0_sub_price'])
        #
        #         if template_data['price_0_result_keep'] == '保留分':
        #             return str(round(res_price, 2))
        #         elif template_data['price_0_result_keep'] == '保留角':
        #             return str(round(res_price, 1))
        #         else:
        #             return str(round(res_price, 0))
        #     elif template_data['price_x_show'] and float(price) >= float(template_data['price_x_formula']):
        #         base_price = float(orginal_price) if template_data['price_x_price_type'] == '一口价' else float(price)
        #         res_price = base_price * float(template_data['price_x_price_multiple']) + float(
        #             template_data['price_x_add_price']) - float(template_data['price_x_sub_price'])
        #         if template_data['price_x_result_keep'] == '保留分':
        #             return str(round(res_price, 2))
        #         elif template_data['price_x_result_keep'] == '保留角':
        #             return str(round(res_price, 1))
        #         else:
        #             return str(round(res_price, 0))
    return price


def getSku(sk, data, template_data):
    if sk.endswith(';'):
        sk = sk[0:-1]
    skus = data['skus']
    price_str = ''
    quantity = 0
    for sku in skus:
        if sk == sku['properties']:
            # price_str = str(sku['price'])
            price_str = handelPriceByTemplate(str(sku['price']), str(sku['orginal_price']),
                                              sku.get('isMin'), template_data)
            quantity = sku['quantity']
            break
    return price_str, quantity


def getPropsKey(name, props_list):
    for key, val in props_list.items():
        if name == val:
            return key
    return ''


def get_prop_img(data, key):
    props_img = data.get('props_img')
    if props_img:
        for k, v in props_img.items():
            if k == key:
                return v
    return ''


def upload_goods_end(playwright, browser, context, page1):
    tempfiles = glob.glob('temp/*')
    for temfile in tempfiles:
        os.remove(temfile)
    page1.close()
    context.close()
    browser.close()
    playwright.stop()


def get_verify_code(phone, flag):
    params = {
        'phone': phone,
        'flag': flag
    }
    try:
        res = requests.post(f'http://{domain}/api/ddmanager/getVerificationCode', params=params, timeout=10)
        if res.status_code == 200:
            js = res.json()
            if js.get('code') == 0:
                return True, js.get('msg')
            else:
                return False, js.get('msg')

    except:
        print(traceback.format_exc())
    return False, '系统异常'


def login(phone, code):
    params = {
        'phone': phone,
        'code': code,
    }
    try:
        res = requests.post(f'http://{domain}/api/ddmanager/login', params=params)
        if res.status_code == 200:
            js = res.json()
            if js.get('code') == 0:
                return True, js.get('data')
            else:
                return False, js.get('msg')
    except:
        print(traceback.format_exc())
    return False, '系统异常'


def refreshUser(phone):
    params = {
        'phone': phone,
    }
    try:
        res = requests.post(f'http://{domain}/api/ddmanager/refreshUser', params=params)
        if res.status_code == 200:
            js = res.json()
            if js.get('code') == 0:
                return True, js.get('data')
            else:
                return False, js.get('msg')
    except:
        print(traceback.format_exc())
    return False, '系统异常'


def register(phone, code):
    params = {
        'phone': phone,
        'code': code
    }
    try:
        res = requests.post(f'http://{domain}/api/ddmanager/register', params=params)
        if res.status_code == 200:
            js = res.json()
            if js.get('code') == 0:
                return True, js.get('msg')
            else:
                return False, js.get('msg')
    except:
        print(traceback.format_exc())
    return False, '系统异常'


def ban_goods(phone, info):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(channel='chrome', headless=True, args=['--start-maximized',
                                                                                '--disable-blink-features=AutomationControlled'])
    context = browser.new_context(no_viewport=True, ignore_https_errors=True, storage_state=f'cache/{phone}.json')
    context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
    context.add_init_script(
        "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
    page = context.new_page()

    try:
        page.goto('https://fxg.jinritemai.com/ffa/g/list', timeout=24 * 60 * 60 * 1000)
        page.wait_for_selector('//th[contains(text(),"商品信息")]', timeout=60 * 60 * 1000)
        time.sleep(1)
        zdls = page.locator('//span[text()="知道了"]/..').all()
        if len(zdls) > 0:
            for zdl in zdls:
                try:
                    zdl.click(timeout=1000)
                except:
                    pass
        data_list = []
        while True:
            tr_list = page.locator('//div[@class="ecom-g-table-content"]/table/tbody/tr').all()
            for tr in tr_list:
                tds = tr.locator('//td').all()
                sales = tds[4].locator('//div/div[1]').text_content()
                sales_int = int(sales)
                if sales_int <= int(info['order_ct_min_str']):
                    tds[0].locator('//input[@type="checkbox"]').click()
                    # tds[-1].locator('//span[text()="下架"]/..').click()
                    # page.locator('//div[@class="ecom-g-modal-confirm-btns"]/button/span[text()="下架"]/..').click()
                    data = {
                        'title': tds[1].locator('//div[contains(@class,"style_productNameNew")]').text_content(),
                        'sales': sales,
                        'price': tds[2].text_content(),
                        'createTm': tds[5].text_content(),
                        'order_ct': sales,
                        'exposure_ct': '0',
                        'exposure_person': '0',
                        'click_person': '0',
                        'like_percent': '0',
                    }
                    data_list.append(data)
            batch_btn = page.locator('//span[text()="批量操作"]').bounding_box()
            page.mouse.move(batch_btn.get('x') + 3, batch_btn.get('y') + 3)
            page.wait_for_selector('//span[text()="批量下架"]')
            page.locator('//span[text()="批量下架"]').click()
            time.sleep(0.5)
            if page.locator('//div[@class="ecom-g-modal-confirm-btns"]/button/span[text()="下架"]/..').is_visible():
                page.locator('//div[@class="ecom-g-modal-confirm-btns"]/button/span[text()="下架"]/..').click()
            next_btn = page.locator('//li[@title="下一页"]')
            if next_btn.get_attribute('aria-disabled') == 'true':
                break
            else:
                next_btn.locator('//button').click()
                time.sleep(1)
        return data_list
    finally:
        page.close()
        context.close()
        browser.close()
        playwright.stop()


def del_goods(phone, info):
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(channel='chrome', headless=True, args=['--start-maximized',
                                                                                '--disable-blink-features=AutomationControlled'])
    context = browser.new_context(no_viewport=True, ignore_https_errors=True, storage_state=f'cache/{phone}.json')
    context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
    context.add_init_script(
        "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
    page = context.new_page()

    try:
        page.goto('https://fxg.jinritemai.com/ffa/g/list', timeout=24 * 60 * 60 * 1000)
        page.wait_for_selector('//th[contains(text(),"商品信息")]', timeout=60 * 60 * 1000)
        time.sleep(1)
        zdls = page.locator('//span[text()="知道了"]/..').all()
        if len(zdls) > 0:
            for zdl in zdls:
                try:
                    zdl.click(timeout=1000)
                except:
                    pass
        data_list = []
        while True:
            tr_list = page.locator('//div[@class="ecom-g-table-content"]/table/tbody/tr').all()
            for tr in tr_list:
                tds = tr.locator('//td').all()
                sales = tds[4].locator('//div/div[1]').text_content()
                sales_int = int(sales)
                if sales_int <= int(info['order_ct_min_str']):
                    # tds[-1].locator('//span[text()="下架"]/..').click()
                    tds[0].locator('//input[@type="checkbox"]').click()
                    # page.locator('//div[@class="ecom-g-modal-confirm-btns"]/button/span[text()="下架"]/..').click()
                    data = {
                        'title': tds[1].locator('//div[contains(@class,"style_productNameNew")]').text_content(),
                        'sales': sales,
                        'price': tds[2].text_content(),
                        'createTm': tds[5].text_content(),
                        'order_ct': sales,
                        'exposure_ct': '0',
                        'exposure_person': '0',
                        'click_person': '0',
                        'like_percent': '0',
                    }
                    data_list.append(data)
            batch_btn = page.locator('//span[text()="批量操作"]').bounding_box()
            page.mouse.move(batch_btn.get('x') + 3, batch_btn.get('y') + 3)
            page.wait_for_selector('//span[text()="批量删除"]')
            page.locator('//span[text()="批量删除"]').click()
            time.sleep(0.5)
            if page.locator('//div[@class="ecom-g-modal-confirm-btns"]/button/span[text()="删除"]/..').is_visible():
                page.locator('//div[@class="ecom-g-modal-confirm-btns"]/button/span[text()="删除"]/..').click()
            next_btn = page.locator('//li[@title="下一页"]')
            if next_btn.get_attribute('aria-disabled') == 'true':
                break
            else:
                next_btn.locator('//button').click()
                time.sleep(1)
        return data_list
    finally:
        page.close()
        context.close()
        browser.close()
        playwright.stop()


if __name__ == '__main__':
    save_tb_upload_record('1', '2')
