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
        versionCode = 8
        versionName = "1.7"
    }

    // Chiave di FitSup (dal 1.7): la passa l'azione «Pubblica APK» di GitHub, presa dai Secrets del repository.
    // Senza (compilazione di controllo sulle PR o sul Mac) si firma con la chiave di debug: quell'APK NON si
    // installa sopra l'app e non va distribuito.
    val fitsupKey = System.getenv("FITSUP_KEYSTORE")

    signingConfigs {
        getByName("debug") {
            // Tutte le firme: alcuni installatori (Xiaomi, Huawei, file manager vecchi) dicono «corrotto» se manca la v1.
            enableV1Signing = true
            enableV2Signing = true
            enableV3Signing = true
        }
        create("fitsup") {
            if (fitsupKey != null) {
                storeFile = file(fitsupKey)
                storeType = "pkcs12"
                storePassword = System.getenv("FITSUP_KEYSTORE_PASSWORD")
                keyAlias = System.getenv("FITSUP_KEY_ALIAS")
                keyPassword = System.getenv("FITSUP_KEYSTORE_PASSWORD")
            }
            enableV1Signing = true
            enableV2Signing = true
            enableV3Signing = true
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            // Gli aggiornamenti automatici si installano solo se la chiave è sempre la stessa: gli APK da
            // distribuire li compila e pubblica solo l'azione «Pubblica APK» (.github/workflows/android-release.yml).
            signingConfig = signingConfigs.getByName(if (fitsupKey != null) "fitsup" else "debug")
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
