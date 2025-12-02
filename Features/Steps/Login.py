import time

from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By


@given(u'I navigate to Login page')
def step_impl(context):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.driver.get("http://tutorialsninja.com/demo/")
    context.driver.find_element(By.XPATH,"//span[normalize-space()='My Account']").click()
    context.driver.find_element(By.XPATH,"//ul[@class='dropdown-menu dropdown-menu-right']//a[normalize-space()='Login']")

@when(u'I enter valid email address and valid password into the field')
def step_impl(context):
    context.driver.find_element(By.ID,"input-email").send_keys("chinnababu406.t@gmail.com")
    context.driver.find_element(By.ID,"input-password").send_keys("input-password")

@when(u'I click on Login Button')
def step_impl(context):
    context.driver.find_element(By.XPATH,"//input[@value='Login']").click()

@then(u'I should get logged in')
def step_impl(context):
    assert context.driver.find_element(By.XPATH,"//div[@class='alert alert-danger alert-dismissible']").is_displayed()
    context.driver.quit()



@when(u'I enter invalid email and password into the field')
def step_impl(context):
    pass




@when(u'I click on Login button')
def step_impl(context):
    pass



@then(u'I should get proper warning massage')
def step_impl(context):
    pass