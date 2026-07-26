async function translateText(){

let text=document.getElementById("inputText").value;

let source=document.getElementById("source").value;

let target=document.getElementById("target").value;

const response=await fetch("/translate",{

method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify({

text:text,

source:source,

target:target

})

});

const data=await response.json();

if(data.translated_text){

document.getElementById("outputText").value=data.translated_text;

}else{

alert(data.error);

}

}

function copyText(){

let output=document.getElementById("outputText");

output.select();

document.execCommand("copy");

alert("Copied Successfully!");

}