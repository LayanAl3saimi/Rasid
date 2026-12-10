document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const cameraType = document.getElementById("cameraType");
    const firmware = document.getElementById("firmware");
    const scanButton = document.querySelector(".scan-button");

    // التحقق من اختيار نوع الكاميرا
    cameraType.addEventListener("change", function () {

        if (this.value === "dashcam") {
            console.log("تم اختيار كاميرا سيارة");
        }

        else if (this.value === "ipcamera") {
            console.log("تم اختيار كاميرا مراقبة");
        }

    });

    // التحقق من الملف المختار
    firmware.addEventListener("change", function () {

        const file = this.files[0];

        if (!file) {
            return;
        }

        const allowedExtensions = ["bin", "img", "fw", "zip"];
        const extension = file.name.split(".").pop().toLowerCase();

        if (!allowedExtensions.includes(extension)) {

            alert("نوع الملف غير مدعوم. الرجاء اختيار ملف Firmware صحيح.");

            this.value = "";
            return;
        }

        alert("تم اختيار الملف بنجاح: " + file.name);

    });

    // التحقق قبل إرسال طلب الفحص
    form.addEventListener("submit", function (event) {

        if (!cameraType.value) {

            event.preventDefault();
            alert("الرجاء اختيار نوع الكاميرا.");
            return;

        }

        if (!firmware.files.length) {

            event.preventDefault();
            alert("الرجاء رفع ملف Firmware.");
            return;

        }

        scanButton.textContent = "جاري رفع الملف...";
        scanButton.disabled = true;

    });

});
