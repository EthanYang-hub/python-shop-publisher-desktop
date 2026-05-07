import time

from playwright.sync_api import sync_playwright
import pandas as pd

p = sync_playwright().start()
browser = p.chromium.connect_over_cdp('http://localhost:9222')
context = browser.contexts[0]
page = context.pages[0]

type1_list1 = page.locator(
    '//div[@class="index_cat1__2QQ0Q style_overflowScroll__1Sjie"]//div[contains(@class,"index_catItem__2734E")]').all()

type1_list2 = page.locator(
    '//div[@class="index_cat1__2QQ0Q style_overflowScroll__1Sjie"]//div[@class="ecom-g-tree-list-holder-inner"]//div[contains(@class,"ecom-g-tree-treenode ecom-g-tree-treenode")]').all()

start1 = ''
start = ''
for type1 in type1_list2:
    print(type1.text_content())
    if start1:
        if start1 == type1.text_content():
            start1 = ''
        else:
            continue
    type1.click()
    time.sleep(1)
    type1_1_list = page.locator(
        '//span[contains(@class,"ecom-g-tree-node-content-wrapper ecom-g-tree-node-content-wrapper-normal")]').all()
    for type1_1 in type1_1_list:
        type1_name = type1_1.text_content()
        if start:
            if start == type1_name:
                start = ''
            continue
        print('1==', type1_name)
        with open('一级类目1.txt', mode='a', encoding='utf-8', newline='') as f:
            f.write(type1_name + '\n')
            f.flush()
        type1_1.click()
        time.sleep(1)
        type2_list = page.locator(
            '//div[@class="index_cat2__3Cmo1 style_overflowScroll__1Sjie"]//div[contains(@class,"index_catItem__2734E")]').all()
        for type2 in type2_list:
            type2_name = type2.text_content()
            type2_name = type2_name.replace('0元试运营', '')
            print('2==', type2_name)
            with open('二级类目1.txt', mode='a', encoding='utf-8', newline='') as f:
                f.write(type2_name + '\n')
                f.flush()
            if type2.locator('//span[@class="ecom-g-sp-icon sp-icon-parcel index_right__19S-I"]').is_visible():
                type2.click()
                time.sleep(1)
                try:
                    cancels = page.locator(
                        '//div[@class="ecom-g-modal-confirm-body-wrapper"]//span[text()="取消"]/..').all()
                    for cancel in cancels:
                        cancel.click()
                        time.sleep(0.5)
                except:
                    pass
                type3_list = page.locator(
                    '//div[@class="index_cat3__3XnjW style_overflowScroll__1Sjie"][1]//div[contains(@class,"index_catItem__2734E")]').all()
                for type3 in type3_list:
                    type3_name = type3.text_content()
                    type3_name = type3_name.replace('0元试运营', '')
                    print('3==', type3_name)
                    with open('三级类目1.txt', mode='a', encoding='utf-8', newline='') as f:
                        f.write(type3_name + '\n')
                        f.flush()
                    if type3.locator('//span[@class="ecom-g-sp-icon sp-icon-parcel index_right__19S-I"]').is_visible():
                        type3.click()
                        time.sleep(1)
                        try:
                            cancels = page.locator(
                                '//div[@class="ecom-g-modal-confirm-body-wrapper"]//span[text()="取消"]/..').all()
                            for cancel in cancels:
                                cancel.click()
                                time.sleep(0.5)
                        except:
                            pass
                        type4_list = page.locator(
                            '//div[@class="index_cat3__3XnjW style_overflowScroll__1Sjie"][2]//div[contains(@class,"index_catItem__2734E")]').all()
                        for type4 in type4_list:
                            type4_name = type4.text_content()
                            type4_name = type4_name.replace('0元试运营', '')
                            print('4==', type4_name)
                            with open('四级类目1.txt', mode='a', encoding='utf-8', newline='') as f:
                                f.write(type4_name + '\n')
                                f.flush()
