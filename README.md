# Hisse Performans yedek kurulumu

Bu paket mevcut paneli, veri çekme kodunu ve kapanış raporunu şirketin GitHub organizasyonunda çalıştırmak içindir. Paket 1 Aralık 2026 kapanış verisini içerir. Yeni veri ve rapor ilk başarılı çalıştırmada üretilir.

## 1. GitHub Pages

1. ZIP’i mevcut proje klasörünün dışına açın ve dosyaları şirket organizasyonunda açtığınız yeni GitHub reposunun varsayılan dalına yükleyin. `.github/workflows/update.yml` dahil gizli dosyaları da aktarın.
2. **Settings → Pages → Build and deployment → Source** alanında **GitHub Actions** seçin. Organizasyon politikasının Actions çalıştırmaya ve botun varsayılan dala veri kaydı yapmasına izin verdiğini doğrulayın. Site erişimini ve verilerin yayın kapsamını şirket politikasına göre kontrol edin.
3. **Actions → Verileri güncelle ve yayınla → Run workflow** seçeneğini `test_report` kapalıyken çalıştırın. İş tamamlanınca Pages adresinde paneli, `data.json` ve `rapor.html` dosyalarını açın. Rapordaki panel bağlantısı otomatik olarak bu sitenin adresini kullanır. Özel adres gerekiyorsa Actions değişkeni olarak `PANEL_URL` tanımlayın.
4. Zamanlayıcı hafta içi İstanbul saatiyle 10.20–18.50 arasında yarım saatte bir çalışır. Kapanış için 18.35 ve 19.15’te de çalışır. GitHub yoğunluk nedeniyle çalıştırmaları geciktirebilir. Yarım işlem günlerinde mevcut kapanış kuralı 18.00 saatlik barını bekler ve otomatik e-posta atlaması beklenir.

## 2. Gmail API

1. Şirketin yönettiği gönderici posta kutusunu belirleyin. Bir Google Cloud projesinde **Gmail API**’yi etkinleştirin ve **Google Auth Platform → Clients** altında **Desktop app** türünde bir OAuth istemcisi oluşturun. Şirketin Google Workspace kuruluşu uygunsa OAuth uygulamasını **Internal** seçin. Dış erişimli **Testing** modunda Gmail kapsamına verilen yenileme belirtecinin ömrü yedi gündür.
2. İstemci JSON dosyasını repo dışına indirin. Python 3.12 ve PowerShell ile bir kez OAuth onayı alın. Tarayıcı açıldığında gönderici posta kutusunu seçin. Aşağıdaki ilk yolu indirdiğiniz dosyanın yoluyla değiştirin.

   ```powershell
   python -m pip install google-auth-oauthlib
   python gmail_oauth.py "C:\Ozel\client_secret.json" "C:\Ozel\gmail-refresh.txt"
   ```

3. Yeni repoda **Settings → Secrets and variables → Actions → Secrets** altında aşağıdaki değerleri tanımlayın. Bilgileri koda, repo dosyalarına veya Actions loglarına eklemeyin. Belirteci ekledikten sonra yerel belirteç dosyasını kaldırın veya kurumun parola kasasında saklayın.

   | Secret | Değer |
   | --- | --- |
   | `MAIL_USER` | OAuth onayını veren gönderici adresi |
   | `GMAIL_CLIENT_ID` | OAuth istemci kimliği |
   | `GMAIL_CLIENT_SECRET` | OAuth istemci gizli anahtarı |
   | `GMAIL_REFRESH_TOKEN` | Yardımcı aracın oluşturduğu dosyadaki yenileme belirteci |
   | `MAIL_TEST_TO` | Yalnızca test için ayrılmış tek posta kutusu |
   | `MAIL_TO` | Virgülle ayrılmış gerçek dağıtım listesi |

4. Actions’ı `test_report` seçili olarak elle çalıştırın ve **[TEST]** mesajının ulaştığını doğrulayın. Test koşusu yalnızca `MAIL_TEST_TO` adresini kullanır ve normal gönderim kaydını değiştirmez.

## 3. Geçiş ve arıza

- Yedekte gerçek dağıtımı kapalı tutmak için Actions **Variables** bölümünde `REPORT_ENABLED` değişkenini boş bırakın veya `false` yapın. Eski üretim gönderimini kapattıktan sonra yeni repoda `REPORT_ENABLED=true` tanımlayın. Geçişi işlem günü başlamadan yapın veya eski kurulum o gün e-posta gönderdiyse yedekte gerçek gönderimi sonraki işlem gününde açın.
- Normal rapor İstanbul saatiyle 18.30–19.40 arasında, günün kapanışı doğrulandığında gönderilir. GitHub’da `report_state.json` içinde rapor tarihi ve Gmail mesaj kimliği yer alır. Alıcıya teslimi posta kutusu üzerinden doğrulayın.
- Actions’ta Gmail gönderimi ya da Git kaydı hata verirse, özellikle zaman aşımında, tekrar denemeden önce göndericinin **Gönderilmiş** klasörünü kontrol edin. Gmail mesajı kabul ettiği halde sonuç kaydedilememiş olabilir. Gerekirse otomatik gönderimi geçici olarak kapatın ve yalnızca doğruladıktan sonra yeniden açın.
- Kaynak hatasında son kullanılabilir veri korunur. Panel açık olsa bile işlem gününü ve son güncelleme saatini kontrol edin.

[GitHub Pages yayın ayarları](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-a-github-pages-site) · [Gmail API gönderimi](https://developers.google.com/workspace/gmail/api/guides/sending) · [Google OAuth Desktop uygulamaları](https://developers.google.com/identity/protocols/oauth2/native-app)
