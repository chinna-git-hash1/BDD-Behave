import time

from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By

@given(u'I got navigate to home page')
def step_impl(context):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.driver.get("http://tutorialsninja.com/demo/")
    time.sleep(2)

@when(u'I enter valid product into the search box field')
def step_impl(context):
    context.driver.find_element(By.NAME,"search").send_keys("HP")
    time.sleep(2)

@when(u'I click on Search button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//button[@class='btn btn-default btn-lg']").click()
    time.sleep(2)

@then(u'Valid product should be get displayed in search result')
def step_impl(context):
    assert context.driver.find_element(By.LINK_TEXT,"HP LP3065").is_displayed()
    context.driver.quit()

@when(u'I enter invalid product into the search box field')
def step_impl(context):
    context.driver.find_element(By.NAME,"search").send_keys("Honda")



@then(u'Proper message should be displayed in search result')
def step_impl(context):
     exp_text="There is no product that matches the search criteria."
     context.driver.find_element(By.XPATH,"//input[@id='button-search']/following-sibling::p")\
         .text.__eq__(exp_text)
     context.driver.quit()