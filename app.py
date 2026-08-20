<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ML Model Predictor</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-900 text-slate-100 min-h-screen flex items-center justify-center p-4">
    <div class="max-w-md w-full bg-slate-800 rounded-2xl shadow-2xl border border-slate-700 p-8 space-y-6">
        <div class="text-center space-y-2">
            <h1 class="text-3xl font-extrabold bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">
                ML Model Inference
            </h1>
            <p class="text-sm text-slate-400">Enter comma-separated features to run predictions</p>
        </div>

        <form id="predictionForm" class="space-y-4">
            <div>
                <label for="features" class="block text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">
                    Input Features
                </label>
                <input 
                    type="text" 
                    id="features" 
                    name="features" 
                    placeholder="e.g. 5.1, 3.5, 1.4, 0.2" 
                    required
                    class="w-full px-4 py-3 bg-slate-900 border border-slate-700 rounded-xl focus:ring-2 focus:ring-blue-500 focus:outline-none text-slate-100 placeholder-slate-500 transition"
                >
            </div>

            <button 
                type="submit" 
                class="w-full py-3 px-4 bg-gradient-to-r from-blue-500 to-emerald-500 hover:from-blue-600 hover:to-emerald-600 text-white font-semibold rounded-xl shadow-lg transform transition active:scale-95 flex items-center justify-center"
            >
                Generate Prediction
            </button>
        </form>

        <div id="resultBox" class="hidden rounded-xl p-4 transition-all">
            <p class="text-xs uppercase tracking-wider font-semibold text-slate-400">Result</p>
            <p id="resultText" class="text-xl font-bold mt-1 text-slate-100"></p>
        </div>
    </div>

    <script>
        document.getElementById('predictionForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const resultBox = document.getElementById('resultBox');
            const resultText = document.getElementById('resultText');
            const formData = new FormData(e.target);

            resultBox.classList.remove('hidden', 'bg-emerald-950', 'border-emerald-500', 'bg-rose-950', 'border-rose-500');
            resultText.innerText = "Processing...";

            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();

                if (data.success) {
                    resultBox.classList.add('bg-emerald-950', 'border', 'border-emerald-500');
                    resultText.innerText = `Output: ${data.prediction}`;
                } else {
                    resultBox.classList.add('bg-rose-950', 'border', 'border-rose-500');
                    resultText.innerText = `Error: ${data.error}`;
                }
            } catch (err) {
                resultBox.classList.add('bg-rose-950', 'border', 'border-rose-500');
                resultText.innerText = "Failed to connect to model service.";
            }
        });
    </script>
</body>
</html>
