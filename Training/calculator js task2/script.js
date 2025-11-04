let display = document.getElementById('display');
let expression = ''; //نخزن فيه الناتج الي حيطلع على الشاشه

function press(value) {
  if (display.innerText === '') {
    display.innerText = value;
  } else {
    display.innerText += value;
  }
  expression += value;
}


function clearDisplay() {
  display.innerText = '0';
  expression = '';
}
//عملت انه اول ما تفتح الاله ما بكون اشي بس لما تكبس على c تصير صفر 

function calculate() {
  try {
    let result = eval(expression);//بحسب العمليه  المخزنه بال expression
    display.innerText = result;
    expression = result.toString();
  } catch (e) {
    display.innerText = 'Error';
    expression = '';
  }
}


/* انتبهت انه الفيدو ما بعرض عمليه الادخال بس الناتج 
هون بنغير على ال press 
function press(value) {
  expression += value;
}
  هيك بتخزن بس 
  وبنغير على calculate

  function calculate() {
  try {
    let result = eval(expression);
    display.innerText = result;
    expression = result.toString(); // حتى تقدري تكملي عليه
  } catch (e) {
    display.innerText = 'Error';
    expression = '';
  }
}

*/