  const wrapper_Left = document.querySelector('.wrapperLeft');

  // GALLERY BUTTONS

  const servicesBtn = document.querySelector('.servicesBtn');

 
  servicesBtn.addEventListener('click', (event)=>{
  event.preventDefault();
  wrapper_Left.classList.add('active');
});


 const homeBtn = document.querySelector('.homeBtn');

 
 homeBtn.addEventListener('click', (event)=>{
 event.preventDefault();

 wrapper_Left.classList.remove('active');
 wrapperRight.classList.remove('active');
});
 
 // THE LOGIN_REGISTER WRAPPER

 const wrapperRight = document.querySelector('.wrapperRight');

 const accountsBtn = document.querySelector('.accountsBtn');

 accountsBtn.addEventListener('click', (event)=>{
  event.preventDefault();
  wrapperRight.classList.add('active');
});

 const wrapperLoginRegister = document.querySelector('.wrapperLogin-Register');

 const registerLink = document.querySelector('.register-link');

 registerLink.addEventListener('click', ()=> {
  wrapperLoginRegister.classList.add('now');
});

  //ACCOUNTS BUTTONS

 const loginLink = document.querySelector('.login-link');

 
 loginLink.addEventListener('click', ()=> {
 wrapperLoginRegister.classList.remove('now');
   
});

 /*   

  //LOGIN AND REGISTER POPUPS

 const popUpLoginBtn = document.querySelector('.popUpLogin');

 popUpLoginBtn.addEventListener('click', (event)=> {
  event.preventDefault();
  feedbackWrapper.classList.remove('active');
  listItemsWrapper.classList.remove('active');
  listItemsSearchWrapper.classList.remove('active');
  newUserWrapper.classList.remove('active');
  reportWrapper.classList.remove('active');

  wrapperLoginRegister.classList.add('active-popup');
});


 const popUpRegisterBtn = document.querySelector('.popUpRegister');

 popUpRegisterBtn.addEventListener('click', (event)=> {
  event.preventDefault();
  feedbackWrapper.classList.remove('active');
  listItemsWrapper.classList.remove('active');
  listItemsSearchWrapper.classList.remove('active');
  newUserWrapper.classList.remove('active');
  reportWrapper.classList.remove('active');

  wrapperLoginRegister.classList.add('active-popup-reg');
});

  const logUserOut = document.querySelector('.logoutUser');

  logUserOut.addEventListener('click', (event)=>{
  event.preventDefault();
});

*/

  // THE CLOSING ICON

  const iconClosePopUp = document.getElementById('iconClose');

  iconClosePopUp.addEventListener('click', ()=> {
  wrapperLoginRegister.classList.remove('active-popup');
  wrapperLoginRegister.classList.remove('active-popup-reg');
});

  //NEW USER HANDLING

  const newUserWrapper = document.querySelector(".newUserWrapper");

  const newUSerLink = document.getElementById("newUserLink");
  
  newUSerLink.addEventListener('click', (event)=>{
  event.preventDefault();
  feedbackWrapper.classList.remove('active');
  listItemsWrapper.classList.remove('active');
  listItemsSearchWrapper.classList.remove('active');
  reportWrapper.classList.remove('active');

  newUserWrapper.classList.add('active');

});

  const newUserGotit = document.querySelector(".newUserGotit");

  newUserGotit.addEventListener('click', ()=>{
  newUserWrapper.classList.remove('active');
});
 
  


  //LIST ITEMS UPLOAD WRAPPER POPIN AND POPOUT
  const listItemsWrapper = document.querySelector('.listItemsUploadWrapper');

  const popOutItemsWrapper = document.querySelector('.uploadItem');
  popOutItemsWrapper.addEventListener('click', (event)=>{
  event.preventDefault();
  wrapperRight.classList.remove('active');
  wrapperLoginRegister.classList.remove('active-popup');
  wrapperLoginRegister.classList.remove('active-popup-reg');
  feedbackWrapper.classList.remove('active');
  listItemsSearchWrapper.classList.remove('active');
  newUserWrapper.classList.remove('active');
  reportWrapper.classList.remove('active');

  listItemsWrapper.classList.add('active');
});

  const popInItemsWrapper = document.getElementById('closeItemsWrapper');
  popInItemsWrapper.addEventListener('click', ()=>{
  listItemsWrapper.classList.remove('active');
});

  //UPLOAD DROPDOWN LIST ACTION
  document.getElementById('personal_docs').addEventListener("change",function(){
  var selectedOption = this.value;
  if (selectedOption !== "") {
    window.location.href = selectedOption;
  }
});

  document.getElementById('electronic_gadgets').addEventListener("change",function(){
  var selectedOption = this.value;
  if (selectedOption !== "") {
    window.location.href = selectedOption;
  }
});

  document.getElementById('personal_items').addEventListener("change",function(){
  var selectedOption = this.value;
  if (selectedOption !== "") {
    window.location.href = selectedOption;
  }
});

  //SEARCH DROPDOWN LIST ACTION
  document.getElementById('personal_docs_search').addEventListener("change",function(){
  var selectedOption = this.value;
  if (selectedOption !== "") {
    window.location.href = selectedOption;
  }
});

  document.getElementById('electronic_gadgets_search').addEventListener("change",function(){
  var selectedOption = this.value;
  if (selectedOption !== "") {
    window.location.href = selectedOption;
  }
});

  document.getElementById('personal_items_search').addEventListener("change",function(){
  var selectedOption = this.value;
  if (selectedOption !== "") {
    window.location.href = selectedOption;
  }
});


 
  //LIST ITEMS SEARCH WRAPPER POPIN AND POPOUT
  const listItemsSearchWrapper = document.querySelector('.listItemsSearchWrapper');

  const popOutItemsSearchWrapper = document.querySelector('.searchItemPopup');
  popOutItemsSearchWrapper.addEventListener('click', (event)=>{
  event.preventDefault();
  wrapperRight.classList.remove('active');
  wrapperLoginRegister.classList.remove('active-popup');
  wrapperLoginRegister.classList.remove('active-popup-reg');
  feedbackWrapper.classList.remove('active');
  listItemsWrapper.classList.remove('active');
  newUserWrapper.classList.remove('active');
  reportWrapper.classList.remove('active');

  listItemsSearchWrapper.classList.add('active');
});

  const popInItemsSearchWrapper = document.getElementById('closeItemsSearchWrapper');
  popInItemsSearchWrapper.addEventListener('click', ()=>{
  listItemsSearchWrapper.classList.remove('active');
});

  //POPIN AND POPOUT THE FEEDBACK WRAPPER
  feedbackWrapper = document.querySelector('.rateUsWrapper');

  const giveFeedback = document.querySelector('.giveFeedback');
  giveFeedback.addEventListener('click', (event)=>{
  event.preventDefault();
  wrapperRight.classList.remove('active');
  wrapperLoginRegister.classList.remove('active-popup');
  wrapperLoginRegister.classList.remove('active-popup-reg');
  listItemsWrapper.classList.remove('active');
  listItemsSearchWrapper.classList.remove('active');
  newUserWrapper.classList.remove('active');
  reportWrapper.classList.remove('active');

  feedbackWrapper.classList.add('active');
});

  closeFeedback = document.querySelector('.close-rate');
  closeFeedback.addEventListener('click', (event)=>{
  event.preventDefault();
  feedbackWrapper.classList.remove('active');
});



  //POPIN AND POPOUT THE REPORT WRAPPER
  const reportWrapper = document.querySelector('.reportWrapper');

  const reportWrapperPopup = document.querySelector('.reportItem');
  reportWrapperPopup.addEventListener('click', (event)=>{
  event.preventDefault();
  wrapperRight.classList.remove('active');
  wrapperLoginRegister.classList.remove('active-popup');
  wrapperLoginRegister.classList.remove('active-popup-reg');
  listItemsWrapper.classList.remove('active');
  listItemsSearchWrapper.classList.remove('active');
  newUserWrapper.classList.remove('active');
  feedbackWrapper.classList.remove('active');

  reportWrapper.classList.add('active');
});

  const closeReportWrapper = document.querySelector('.close-report');
  closeReportWrapper.addEventListener('click', (event)=>{
  event.preventDefault();

  reportWrapper.classList.remove('active');
});    

function thankRater(){
var raterName = document.getElementById("raterName").value;

alert("Thank you "+raterName+" for your feedback");
}

function registerSuccess(){
alert("Registration Successful!");  
}

 
/*
//NEWSLETTER SUBSCRIBERS
$(document).ready(function(){
  $('#newsForm').submit(function(event){
    event.preventDefault();

    var email = $('#newsMail').val(); //get email input value

    var csrf_token = $('input[name="csrfmiddlewaretoken"]').val(); //Retreive csrf token

    $.ajax({
      type: 'POST',
      url: '/subscribe_to_newsletter/' ,
      data: {'newsMail': email, 'csrfmiddlewaretoken':csrf_token},
      success:
      function (response){
        if (response.success) {
          alert('Subscription successful!');
        }else{
          alert('Subscription failed. Please try again.');
        }
      }
    });
  });
});
*/