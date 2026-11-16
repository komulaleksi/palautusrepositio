*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Reset Application Create User And Go To Register Page

*** Test Cases ***

Register With Valid Username And Password
    Click  button >> text=Register
    Set Username  pekka
    Set Password  pekka123
    Set Password Confirmation  pekka123
    Click  button >> text=Register
    Register Should Succeed

Register With Too Short Username And Valid Password
    Click  button >> text=Register
    Set Username  pe
    Set Password  pekka123
    Set Password Confirmation  pekka123
    Click  button >> text=Register
    Register Should Fail With Message  Username must be at least 3 characters long

Register With Valid Username And Too Short Password
    Click  button >> text=Register
    Set Username  pekka
    Set Password  pek
    Set Password Confirmation  pek
    Click  button >> text=Register
    Register Should Fail With Message  Password must be at least 8 characters long

Register With Password Containing Only Letters
    Click  button >> text=Register
    Set Username  pekka
    Set Password  pekkalainen
    Set Password Confirmation  pekkalainen
    Click  button >> text=Register
    Register Should Fail With Message  Password cannot contain only letters

Register With Username That Is Already In Use
    Click  button >> text=Register
    Set Username  juha
    Set Password  juha1234
    Set Password Confirmation  juha1234
    Click  button >> text=Register
    Register Should Fail With Message  Username is already taken

*** Keywords ***

Reset Application Create User And Go To Register Page
  Reset Application
  Create User  juha  juha1234
  Go To Register Page

Register Should Succeed
    Welcome Page Should Be Open

Set Password Confirmation
    [Arguments]  ${password}
    Fill Secret  id=password_confirmation  $password

Register Should Fail With Message
    [Arguments]  ${message}
    Register Page Should Be Open
    Get Text  body  *=  ${message}