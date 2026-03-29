let weightHistory = [];
let chart;

function startCamera(){
    navigator.mediaDevices.getUserMedia({video:true})
    .then(stream=>{
        document.getElementById("camera").srcObject=stream;
    });
}

function capture(){
    alert("Captured!");
}

async function analyze(){

    document.getElementById("loader").style.display="flex";

    let height=document.getElementById("height").value;
    let weight=document.getElementById("weight").value;

    let formData=new FormData();
    formData.append("height",height);
    formData.append("weight",weight);

    let res=await fetch("/predict",{method:"POST",body:formData});
    let data=await res.json();

    setTimeout(()=>{
        document.getElementById("loader").style.display="none";

        document.getElementById("bmi").innerHTML=data.bmi;
        document.getElementById("category").innerHTML=data.category;
        document.getElementById("vegDiet").innerHTML=data.veg.join(", ");
        document.getElementById("nonvegDiet").innerHTML=data.nonveg.join(", ");
        document.getElementById("suggest").innerHTML=data.avoid.join(", ");

        document.getElementById("schedule").innerHTML=
        `Morning: ${data.schedule.morning}<br>
         Lunch: ${data.schedule.lunch}<br>
         Dinner: ${data.schedule.dinner}`;

        document.getElementById("ai").innerHTML=data.ai;

        weightHistory=[weight];
        drawGraph();

    },2000);
}

function drawGraph(){
    let ctx=document.getElementById("myChart");
    if(chart) chart.destroy();

    chart=new Chart(ctx,{
        type:"line",
        data:{
            labels:["Day 1"],
            datasets:[{label:"Weight",data:weightHistory}]
        }
    });
}