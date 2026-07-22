console.log("✅ SCRIPT LOADED");


const API_URL = "http://127.0.0.1:8000";



document.addEventListener("DOMContentLoaded", function(){


    const button = document.getElementById("predictButton");


    console.log("BUTTON:", button);



    loadPreviousPrediction();



    button.addEventListener(
        "click",
        predictFlower
    );

});




// ===============================
// Prediction Function
// ===============================

async function predictFlower(){


    console.log("✅ BUTTON CLICKED");


    const predictionBox =
        document.getElementById("prediction");


    const confidenceBox =
        document.getElementById("confidence");


    const modelBox =
        document.getElementById("selectedModel");



    predictionBox.innerHTML =
        "⏳ Predicting...";



    const data = {


        model:
        document.getElementById("model").value,


        sepal_length:
        Number(document.getElementById("sepal_length").value),


        sepal_width:
        Number(document.getElementById("sepal_width").value),


        petal_length:
        Number(document.getElementById("petal_length").value),


        petal_width:
        Number(document.getElementById("petal_width").value)

    };



    console.log("Sending:", data);



    try{


        const response = await fetch(

            API_URL + "/predict",

            {

                method:"POST",

                headers:{

                    "Content-Type":"application/json"

                },


                body:
                JSON.stringify(data)

            }

        );



        const result =
        await response.json();



        console.log(result);



        displayResult(result);



        // Save in browser

        localStorage.setItem(

            "latestPrediction",

            JSON.stringify(result)

        );



    }



    catch(error){


        console.error(error);


        predictionBox.innerHTML =
        "❌ API Connection Error";

    }

}





// ===============================
// Display Result
// ===============================

function displayResult(result){


    document.getElementById("prediction")
    .innerHTML =

    `
    🌸 Prediction:
    <br>

    <span class="text-green-700">

    ${result.prediction}

    </span>
    `;



    document.getElementById("confidence")
    .innerHTML =

    `
    📊 Confidence:
    ${result.confidence}%
    `;



    document.getElementById("selectedModel")
    .innerHTML =

    `
    🤖 Model:
    ${result.selected_model}
    `;


}





// ===============================
// Load Previous Result
// ===============================

function loadPreviousPrediction(){


    const saved =
    localStorage.getItem(
        "latestPrediction"
    );


    if(saved){


        const result =
        JSON.parse(saved);


        displayResult(result);


        console.log(
            "Previous prediction loaded"
        );


    }


}