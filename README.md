# kuytu-motor

Kişisel kullanım için CEF (Chromium Embedded Framework) derleme tarifi: Windows x64, H.264 ve AAC
çözücüleri açık. Resmî CEF paketleri bunları patent nedeniyle içermez
([cef#3559](https://github.com/chromiumembedded/cef/issues/3559)), bu yüzden MP4 videolar açılmaz.

- Kaynak: CEF ve Chromium'un resmî depoları, `CEF_VERSION` dosyasındaki sürüm. Kaynağa yama eklenmez.
- Takip: günde üç kez resmî sürüm listesine bakılır; yeni sürümde `CEF_VERSION` değişir (`izle.yml`).
- Derleme: `CEF_VERSION` değişince GitHub Actions'ta başlar (`.github/workflows/motor.yml`).
- Sonuç: çalışmanın "cef-distrib-windows64-SÜRÜM" parçası; içinde SHA-256 özeti ve kullanılan `args.gn` bulunur.

Derleme betikleri [BoCEFwPC](https://github.com/KodeinKoders/BoCEFwPC) projesinden alındı (MIT, `LICENSE`).
Derlenen dosyalar MIT değildir: CEF ve Chromium BSD, FFmpeg LGPL lisanslıdır. H.264 ve AAC birçok ülkede
patentlidir; derlenmiş motoru dağıtmak ayrıca lisans gerektirebilir.
