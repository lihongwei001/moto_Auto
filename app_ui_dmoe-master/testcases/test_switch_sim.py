import allure
from page.settinng_page import *

@allure.feature("切换首选通话sim卡模块")
@allure.story("切换首选通话sim卡测试")
#切换默认首选通话sim卡为sim1
def test_switch_call_sim1(main_driver):
    setting_page = SettingPage(main_driver)
    with allure.step("打开双sim卡设置"):
        setting_page.open_dual_sim_card_app()
    with allure.step("切换首选通话sim卡为sim1"):
        setting_page.click_intelligent_card_selection()
        setting_page.click_close_ics_button()
        setting_page.click_switch_call_card1()
#切换默认首选通话sim卡为sim2
def test_switch_call_sim2(main_driver):
    setting_page = SettingPage(main_driver)
    with allure.step("打开双sim卡设置"):
        setting_page.open_dual_sim_card_app()
    with allure.step("切换首选通话sim卡为sim2"):
        setting_page.click_intelligent_card_selection()
        setting_page.click_close_ics_button()
        setting_page.click_switch_call_card2()
#切换默认首选通话sim卡为智能选择
def test_switch_call_sim_intelligent(main_driver):
    setting_page = SettingPage(main_driver)
    with allure.step("打开双sim卡设置"):
        setting_page.open_dual_sim_card_app()
    with allure.step("切换首选通话sim卡为智能选择"):
        setting_page.click_intelligent_card_selection()
        setting_page.click_open_ics_button()
#关闭智能选择
def test_switch_call_sim_close_intelligent(main_driver):
    setting_page = SettingPage(main_driver)
    with allure.step("打开双sim卡设置"):
        setting_page.open_dual_sim_card_app()
    with allure.step("关闭智能选择"):
        setting_page.click_intelligent_card_selection()
        setting_page.click_close_ics_button()