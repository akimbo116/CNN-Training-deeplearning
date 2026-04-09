const tf = require('@tensorflow/tfjs-node');

async function testWebsite(inputArray) {
    // load model
    const model = await tf.loadLayersModel('file://./tfjs_model_keras/model.json');

    // pastikan inputArray panjangnya 30
    if (inputArray.length !== 30) {
        throw new Error('Input harus berisi 30 fitur');
    }

    // buat tensor shape [1,30]
    const inputTensor = tf.tensor2d([inputArray], [1, 30]);

    // prediksi
    const prediction = model.predict(inputTensor);
    const result = prediction.dataSync()[0];

    console.log("Shape: " +model.inputs.map(i => i.shape));

    console.log("Nilai prediksi:", result);
    console.log( result > 0.5 ? "⚠️ Phishing" : "✅ Bukan phishing");
}



(async () => {
    // contoh fitur website (dummy)
    const websiteFeatures = [
        1, 0, 1, 0, 1,  // dst isi sesuai hasil ekstraksi fitur
        0, 1, 0, 1, 1,
        0, 0, 1, 1, 0,
        0, 0, 1, 0, 1,
        1, 0, 0, 1, 1,
        0, 1, 0, 0, 1
    ]; // total 30 angka
    await testWebsite(websiteFeatures);
})();
