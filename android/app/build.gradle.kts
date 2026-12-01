plugins {
    id("com.android.application")
}

android {
    namespace = "app.fitsup.android"
    compileSdk = 35

    defaultConfig {
        applicationId = "app.fitsup.android"
        minSdk = 26
        targetSdk = 35
        versionCode = 6
        versionName = "1.5"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            // Firmata con la chiave di debug DEL MAC (~/.android/debug.keystore): gli aggiornamenti automatici
            // si installano solo se la chiave è sempre la stessa. Compila l'APK da pubblicare sul Mac, non su GitHub.
            signingConfig = signingConfigs.getByName("debug")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    implementation("androidx.core:core:1.13.1")
    implementation("androidx.webkit:webkit:1.12.1")
}
