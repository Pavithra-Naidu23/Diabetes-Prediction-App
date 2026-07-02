const form = document.querySelector("form");

if(form){

form.addEventListener("submit",function(){

const btn=document.getElementById("predictBtn");

btn.innerHTML="<i class='fa-solid fa-spinner fa-spin'></i> Predicting...";

btn.disabled=true;

});

}

function clearForm(){

document.getElementById("predictionForm").reset();

const result=document.getElementById("resultBox");

if(result){

result.remove();

}

const btn=document.getElementById("predictBtn");

btn.innerHTML='<i class="fa-solid fa-magnifying-glass"></i> Predict Diabetes';

btn.disabled=false;

}