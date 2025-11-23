from selene import browser, by, have, be
import os

def test_submit_demoqa_form():
    browser.open("https://demoqa.com/automation-practice-form")  # полная ссылка
    browser.element('#firstName').type('Alex')
    browser.element('#lastName').type('Ivanov')
    browser.element('#userEmail').type('test@test.com')

    browser.all('[name=gender]').element_by(have.value('Male')).element('..').click()

    browser.element('#userNumber').type('9999999999')

    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click()
    browser.element('.react-datepicker__month-select option[value="4"]').click()  # May = 4
    browser.element('.react-datepicker__year-select').click()
    browser.element('.react-datepicker__year-select option[value="1995"]').click()
    browser.element('.react-datepicker__day--015:not(.react-datepicker__day--outside-month)').click()

    browser.element('#subjectsInput').type('Maths').press_enter()
    browser.element('#subjectsInput').type('Physics').press_enter()

    browser.all('[type=checkbox]').element_by(have.value('1')).element("..").click()
    browser.all('[type=checkbox]').element_by(have.value('2')).element("..").click()
    browser.all('[type=checkbox]').element_by(have.value('3')).element("..").click()

    picture_path = os.path.abspath('2.png')
    browser.element('#uploadPicture').set_value(picture_path)

    browser.element('#currentAddress').type('Some address 123')

    browser.element('#state').click()
    browser.all('[id^=react-select][id$=-option-0]').element_by(
        have.exact_text('NCR')).click()
    browser.element('#city').click()
    browser.all('[id^=react-select][id*=-option-]').element_by(
        have.exact_text('Delhi')).click()

    browser.element('#submit').click()

    modal = browser.element('.table-responsive')

    # проверяем, что в таблице есть нужные строки
    modal.should(have.text('Alex Ivanov'))
    modal.should(have.text('test@test.com'))
    modal.should(have.text('Male'))
    modal.should(have.text('9999999999'))
    modal.should(have.text('15 May,1995'))  # правильно!
    modal.should(have.text('Maths, Physics'))
    modal.should(have.text('Sports, Reading, Music'))
    modal.should(have.text('2.png'))
    modal.should(have.text('Some address 123'))
    modal.should(have.text('NCR Delhi'))

