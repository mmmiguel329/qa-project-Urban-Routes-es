import data
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    # Localizadores de ruta
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.XPATH, "//button[contains(text(), 'Pedir un taxi')]")

    # Localizadores de tarifa Comfort
    comfort_tariff_card = (By.XPATH, "//div[contains(@class, 'tcard')]//div[text()='Comfort']/..")
    comfort_tariff_active = (By.XPATH, "//div[contains(@class, 'tcard active')]//div[text()='Comfort']")

    # Localizadores de teléfono
    phone_button = (By.CLASS_NAME, 'np-button')
    phone_input = (By.ID, 'phone')
    phone_next_button = (By.XPATH, "//button[text()='Siguiente']")
    sms_code_input = (By.ID, 'code')
    sms_confirm_button = (By.XPATH, "//button[text()='Confirmar']")
    phone_number_label = (By.CLASS_NAME, 'np-text')

    # Localizadores de tarjeta de crédito
    payment_method_button = (By.CLASS_NAME, 'pp-button')
    add_card_button = (By.XPATH, "//div[text()='Agregar tarjeta']")
    card_number_input = (By.ID, 'number')
    card_code_input = (By.XPATH, "//input[@id='code' and @class='card-input']")
    link_card_button = (By.XPATH, "//div[@class='pp-buttons']//button[text()='Agregar' or text()='Enlace']")
    close_payment_modal_button = (
        By.XPATH,
        "(//div[@class='payment-picker open']//button[@class='close-button section-close'])[1]")
    payment_method_label = (By.CLASS_NAME, 'pp-value-text')

    # Localizadores de requisitos del viaje
    driver_comment_input = (By.ID, 'comment')
    blanket_and_tissues_switch = (By.XPATH, "//div[text()='Manta y pañuelos']/..//span[@class='slider round']")
    blanket_and_tissues_checkbox = (By.XPATH, "//div[text()='Manta y pañuelos']/..//input[@class='switch-input']")
    ice_cream_plus_button = (By.XPATH, "//div[text()='Helado']/..//div[@class='counter-plus']")
    ice_cream_counter_value = (By.XPATH, "//div[text()='Helado']/..//div[@class='counter-value']")

    # Localizadores de búsqueda y asignación de taxi
    order_taxi_button = (By.CLASS_NAME, 'smart-button')
    search_taxi_modal = (By.CLASS_NAME, 'order-body')
    driver_rating_badge = (By.CLASS_NAME, 'order-btn-rating')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def set_from(self, from_address):
        self.wait.until(
            expected_conditions.visibility_of_element_located(self.from_field)).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            expected_conditions.visibility_of_element_located(self.to_field)).send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_request_taxi_button(self):
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.request_taxi_button)).click()

    def select_comfort_tariff(self):
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.comfort_tariff_card)).click()

    def is_comfort_tariff_selected(self):
        return self.wait.until(
            expected_conditions.visibility_of_element_located(self.comfort_tariff_active)).is_displayed()

    def fill_phone_number(self, phone):
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.phone_button)).click()
        self.wait.until(
            expected_conditions.visibility_of_element_located(self.phone_input)).send_keys(phone)
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.phone_next_button)).click()
        code = retrieve_phone_code(self.driver)
        self.wait.until(
            expected_conditions.visibility_of_element_located(self.sms_code_input)).send_keys(code)
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.sms_confirm_button)).click()

    def get_phone_number_text(self):
        return self.wait.until(
            expected_conditions.visibility_of_element_located(self.phone_number_label)).text

    def add_credit_card(self, card_number, card_code):
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.payment_method_button)).click()
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.add_card_button)).click()
        number_field = self.wait.until(
            expected_conditions.visibility_of_element_located(self.card_number_input))
        number_field.send_keys(card_number)
        self.wait.until(
            expected_conditions.visibility_of_element_located(self.card_code_input)).send_keys(card_code)
        number_field.click()
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.link_card_button)).click()
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.close_payment_modal_button)).click()

    def get_payment_method_text(self):
        return self.wait.until(
            expected_conditions.visibility_of_element_located(self.payment_method_label)).text

    def set_driver_message(self, message):
        self.wait.until(
            expected_conditions.visibility_of_element_located(self.driver_comment_input)).send_keys(message)

    def get_driver_message(self):
        return self.driver.find_element(*self.driver_comment_input).get_property('value')

    def order_blanket_and_tissues(self):
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.blanket_and_tissues_switch)).click()

    def is_blanket_and_tissues_selected(self):
        return self.driver.find_element(*self.blanket_and_tissues_checkbox).is_selected()

    def order_two_ice_creams(self):
        plus_btn = self.wait.until(
            expected_conditions.element_to_be_clickable(self.ice_cream_plus_button))
        plus_btn.click()
        plus_btn.click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ice_cream_counter_value).text

    def click_order_taxi(self):
        self.wait.until(
            expected_conditions.element_to_be_clickable(self.order_taxi_button)).click()

    def is_search_modal_displayed(self):
        return self.wait.until(
            expected_conditions.visibility_of_element_located(self.search_taxi_modal)).is_displayed()

    def wait_for_driver_info(self):
        return WebDriverWait(self.driver, 45).until(
            expected_conditions.visibility_of_element_located(self.driver_rating_badge)).is_displayed()


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # registro de rendimiento necesario para recuperar el código de confirmación del teléfono
        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.maximize_window()

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort_tariff(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_tariff()
        assert routes_page.is_comfort_tariff_selected()

    def test_fill_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.fill_phone_number(data.phone_number)
        assert routes_page.get_phone_number_text() == data.phone_number

    def test_add_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_credit_card(data.card_number, data.card_code)
        assert routes_page.get_payment_method_text() == 'Tarjeta'

    def test_write_driver_message(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_driver_message(data.message_for_driver)
        assert routes_page.get_driver_message() == data.message_for_driver

    def test_order_blanket_and_tissues(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.order_blanket_and_tissues()
        assert routes_page.is_blanket_and_tissues_selected()

    def test_order_two_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.order_two_ice_creams()
        assert routes_page.get_ice_cream_count() == '2'

    def test_search_taxi_modal(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_order_taxi()
        assert routes_page.is_search_modal_displayed()

    def test_driver_info_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        assert routes_page.wait_for_driver_info()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
