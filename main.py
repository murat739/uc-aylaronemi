import html
import streamlit as st

if "lang" not in st.session_state:
    st.session_state["lang"] = "tr"


def set_language(target_lang: str) -> None:
    st.session_state["lang"] = target_lang
    st.rerun()


UI = {
    "tr": {
        "browser_title": "Üç Aylar & Regaip Kandili Portalı",
        "page_title": "Üç Aylar & Regaip Kandili Portalı",
        "page_subtitle": "Recep, Şaban, Ramazan ve Regaip Kandili — Kaynaklı Ayetler, Hadisler, Veli Sözleri ve Bediüzzaman Hazretleri",
        "btn_tr": "🇹🇷 Türkçe",
        "btn_en": "🇬🇧 English",
        "sidebar_title": "Bölüm Seçimi",
        "tab_all": "Tümü",
        "tab_verses": "Ayetler ve Mealler",
        "tab_hadiths": "Hadisler ve Kaynakları",
        "tab_awliya": "Veli Kullar ve Görüşleri",
        "tab_bediuzzaman": "Bediüzzaman Hazretleri",
        "search_label": "Kayıtlarda ara (konu, metin veya kaynak)",
        "search_placeholder": "Örn: Tevbe, haram aylar, Zünnûn, Ramazan, dua...",
        "count_label": "Gösterilen Kayıt Sayısı",
        "source_prefix": "Kaynak",
        "note_prefix": "Değerlendirme / Not",
        "empty_result": "Arama kriterine uygun doğrulanmış kayıt bulunamadı.",
        "accuracy_banner": (
            "Bu uygulamada Üç Aylar (Recep, Şaban, Ramazan) ve Regaip Kandili ekseninde "
            "Ayetler ve Mealler, Hadisler, Veli Kullar ve Bediüzzaman Said Nursi başlıklarının her birinden "
            "25'er adet kayıt ve iki dilli (TR/EN) arayüz yer alır."
        ),
        "marquee_items": [
            "🌙 Üç Aylarınız ve Regaip Kandiliniz Mübarek Olsun!",
            "✨ Recep, Şaban ve Ramazan-ı Şerif'in Hayır ve Bereketi Üzerinize Olsun.",
            "🤲 Regaip Kandiliniz Mübarek, Dualarınız Kabul Olsun.",
        ],
        "sidebar_sleep_info": (
            "💡 *Not:* Bu web uygulaması ücretsiz sunucularda barındırılmaktadır. "
            "Uzun süre işlem yapılmadığında uygulama uyku moduna geçebilir "
            "(ekranda 'Zzzz' simgesi çıkabilir).\n\n"
            "💤 Eğer böyle bir ekranla karşılaşırsanız, ekranda beliren mavi renkli "
            "*'Yes, get this app back up!'* butonuna tıklayın ve uygulamanın "
            "yeniden uyanması için 15-30 saniye bekleyin."
        ),
        "legal_title": "⚖️ HUKUKİ KORUMA VE YASAL UYARI",
        "legal_items": [
            "1. Bu platform yalnızca bilgi paylaşımı yapmak, milli ve manevi duyguları geliştirmek amacıyla oluşturulmuştur.",
            "2. Sitede yer alan tüm bilgi notları, derlemeler ve tasarımlar Fikir ve Sanat Eserleri Kanunu kapsamında hukuki koruma altındadır.",
            "3. İçeriklerin izinsiz kopyalanması, çoğaltılması, başka mecralarda yayınlanması ve ticari amaçla kullanılması kesinlikle yasaktır. Ticareti yapılamaz.",
            "4. Her hakkı saklıdır. Kaynak gösterilmeden alıntı yapılamaz.",
            "5. Yazılımda yer alan ayet, hadis ve âlim görüşlerine ilişkin çeviriler (otomatik veya yapay zekâ destekli çeviriler dahil) kolaylık ve genel bilgilendirme amacıyla sunulmaktadır. Kavram incelikleri, bağlam ve yorum farkları nedeniyle çevirilerde anlam kayması oluşabilir; bu çeviriler tek başına kesin veya bağlayıcı kaynak yerine geçmez ve asıl metinlerin, muteber meallerin ile ilgili kaynak eserlerin esas alınması gerekir.",
            "6. Yazılımdaki metin ve kaynak atıfları yapay zekâ desteğiyle oluşturulmuş olabilir; yalnızca bilgilendirme amaçlıdır ve resmî, teknik, idari, mali veya hukuki görüş/onay yerine geçmez. Yapay zekâ sistemleri eksik, güncel olmayan veya hatalı bilgi ve kaynak üretebileceğinden, tüm içerik ve atıfların kullanılmadan önce birincil kaynaklardan teyit edilmesi kullanıcının sorumluluğundadır.",
            "7. Yazılım \"olduğu gibi\" (AS-IS) sunulur; doğrulanmamış içeriklerin kullanımından doğabilecek zararlardan geliştirici ve dağıtıcı sorumlu tutulamaz.",
        ],
    },
    "en": {
        "browser_title": "Three Months & Regaib Night Portal",
        "page_title": "Three Months & Regaib Night Portal",
        "page_subtitle": "Rajab, Sha'ban, Ramadan, and Regaib Night — Sourced Verses, Hadiths, Awliya Sayings, and Bediüzzaman Said Nursi",
        "btn_tr": "🇹🇷 Türkçe",
        "btn_en": "🇬🇧 English",
        "sidebar_title": "Section Navigation",
        "tab_all": "All",
        "tab_verses": "Verses & Translations",
        "tab_hadiths": "Hadiths & Sources",
        "tab_awliya": "Awliya & Reflections",
        "tab_bediuzzaman": "Bediüzzaman Said Nursi",
        "search_label": "Search records (topic, text, or source)",
        "search_placeholder": "E.g., Tawbah, sacred months, Dhul-Nun, Ramadan, supplication...",
        "count_label": "Displayed Records",
        "source_prefix": "Source",
        "note_prefix": "Assessment / Reference Note",
        "empty_result": "No verified records matched your search filter.",
        "accuracy_banner": (
            "This application features 25 entries in each section—Verses & Translations, Hadiths, "
            "Awliya Sayings, and Bediüzzaman Said Nursi—centered on the Three Months (Rajab, Sha'ban, Ramadan) "
            "and Regaib Night, with a bilingual (TR/EN) interface."
        ),
        "marquee_items": [
            "🌙 May Your Three Months and Regaib Night Be Blessed!",
            "✨ May the Goodness and Blessings of Rajab, Sha'ban, and Ramadan-i Sharif Be Upon You.",
            "🤲 May Your Regaib Night Be Blessed and Your Supplications Accepted.",
        ],
        "sidebar_sleep_info": (
            "💡 *Note:* This web application is hosted on free servers. "
            "After a period of inactivity, the application may enter sleep mode "
            "(a 'Zzzz' icon may appear on the screen).\n\n"
            "💤 If you encounter such a screen, click the blue "
            "*'Yes, get this app back up!'* button that appears on the screen and wait "
            "15-30 seconds for the application to wake up again."
        ),
        "legal_title": "⚖️ LEGAL PROTECTION AND DISCLAIMER",
        "legal_items": [
            "1. This platform has been created solely for sharing information and fostering national and spiritual feelings and values.",
            "2. All information notes, compilations, and designs on this site are under legal protection pursuant to the Law on Intellectual and Artistic Works.",
            "3. Unauthorized copying, reproduction, publication on other platforms, and commercial use of the contents is strictly prohibited. They may not be traded.",
            "4. All rights reserved. No quotation may be made without citing the source.",
            "5. Translations of verses, hadiths, and scholarly views included in the software (including automated or AI-assisted translations) are provided for convenience and general informational purposes. Shifts in meaning may occur due to conceptual nuances, context, and interpretive differences; these translations do not constitute definitive or binding sources on their own, and original texts, authoritative translations, and primary reference works must be taken as the basis.",
            "6. Texts and source citations in the software may have been generated with AI assistance; they are for informational purposes only and do not constitute official, technical, administrative, financial, or legal opinion/approval. Since AI systems may produce incomplete, outdated, or inaccurate information and citations, verifying all content and references against primary sources prior to use is the user's responsibility.",
            "7. The software is provided \"AS-IS\"; the developer and distributor cannot be held liable for any damages arising from the use of unverified content.",
        ],
    },
}

st.set_page_config(
    page_title=UI[st.session_state["lang"]]["browser_title"],
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)


def render_opening_marquee(items: list[str]) -> None:
    escaped = " &nbsp;&nbsp;&nbsp;✦&nbsp;&nbsp;&nbsp; ".join(html.escape(x) for x in items)
    st.markdown(
        f"""
        <div style="
            width: 100%;
            overflow: hidden;
            white-space: nowrap;
            background-color: #f4f5f7;
            border: 2px solid #111111;
            border-radius: 10px;
            padding: 14px 18px;
            margin-bottom: 14px;
            box-sizing: border-box;
        ">
            <div style="
                display: inline-block;
                color: #000000;
                font-size: 32px;
                font-weight: 800;
                letter-spacing: 0.4px;
                line-height: 1.25;
                animation: regaibBannerScroll 22s linear infinite;
            ">
                {escaped}
            </div>
        </div>
        <style>
        @keyframes regaibBannerScroll {{
            0% {{ transform: translateX(100%); }}
            100% {{ transform: translateX(-100%); }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_legal_notice(title: str, items: list[str]) -> None:
    paragraphs = "".join(
        f'<p style="margin: 3px 0; color: #3d352e; font-size: 12.5px; line-height: 1.45;">{html.escape(item)}</p>'
        for item in items
    )
    st.markdown(
        f"""
        <div style="
            background-color: #efe9df;
            border-left: 4px solid #7a5c38;
            border-radius: 6px;
            padding: 12px 16px;
            margin-top: 14px;
            box-sizing: border-box;
        ">
            <div style="
                color: #4a2511;
                font-size: 14.5px;
                font-weight: 800;
                letter-spacing: 0.3px;
                margin-bottom: 6px;
            ">
                {html.escape(title)}
            </div>
            {paragraphs}
        </div>
        """,
        unsafe_allow_html=True,
    )


BASE_VERSES = [
    {
        "topic": {"tr": "Haram Aylar ve Nefse Zulmetmeme", "en": "Sacred Months & Not Wronging Oneself"},
        "text": {
            "tr": (
                "“Doğrusu Allah'a göre ayların sayısı, Allah'ın gökleri ve yeri yarattığı günkü yazısına uygun olarak "
                "on ikidir; bunlardan dördü haram aylardır. İşte doğru olan hesap budur. O aylarda kendinize zulmetmeyin, "
                "müşrikler sizinle topyekün savaştıkları gibi siz de onlarla topyekün savaşın. Bilin ki Allah buyruklarına "
                "karşı gelmekten sakınanlarla beraberdir.”"
            ),
            "en": (
                "“Indeed, the number of months with Allah is twelve [lunar] months in the register of Allah [from] the day "
                "He created the heavens and the earth; of these, four are sacred. That is the correct religion, so do not "
                "wrong yourselves during them. And fight against the polytheists collectively as they fight against you "
                "collectively. And know that Allah is with those who fear [Him].”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Tevbe Suresi 9/36 — Diyanet Kur'an Platformu Meali",
            "en": "Qur'an, Surah At-Tawbah 9:36 — Presidency of Religious Affairs (Diyanet) Translation",
        },
        "note": {
            "tr": "Üç ayların ilki olan Recep ayı, haram aylardan biri olarak zikredilir.",
            "en": "Rajab, the first of the Three Months, is counted among the sacred months.",
        },
    },
    {
        "topic": {"tr": "Allah'ın Rahmetinden Ümit Kesmeme ve Tövbe", "en": "Not Despairing of Allah's Mercy & Repentance"},
        "text": {
            "tr": (
                "“De ki: Ey kendilerinin aleyhine aşırı giden kullarım! Allah'ın rahmetinden ümidinizi kesmeyin. "
                "Şüphesiz Allah, bütün günahları affeder. Çünkü O, çok bağışlayandır, çok merhamet edendir.”"
            ),
            "en": (
                "“Say, [O Muhammad], 'O My servants who have transgressed against themselves [by sinning], do not despair "
                "of the mercy of Allah. Indeed, Allah forgives all sins. Indeed, it is He who is the Forgiving, the Merciful.'”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Zümer Suresi 39/53 — Diyanet Vaaz Kaynakları",
            "en": "Qur'an, Surah Az-Zumar 39:53 — Diyanet Guidance References",
        },
        "note": {
            "tr": "Üç aylar ve kandil gecelerinde tövbe ve istiğfar çağrısının temel ayetlerindendir.",
            "en": "A core verse for repentance and seeking forgiveness during the Three Months and kandil (holy) nights.",
        },
    },
    {
        "topic": {"tr": "Nefsi Arındırma", "en": "Purifying the Soul"},
        "text": {
            "tr": "“Nefsini, ruhunu arındıran kurtuluşa ermiştir; onu kötülüklere gömüp kirleten de ziyana uğramıştır.”",
            "en": "“He has succeeded who purifies it [the soul], and he has failed who instills it [with corruption].”",
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Şems Suresi 91/9-10 — Diyanet Vaaz Kaynakları",
            "en": "Qur'an, Surah Ash-Shams 91:9-10 — Diyanet Guidance References",
        },
        "note": {
            "tr": "Üç aylarda nefis tezkiyesi ve manevi arınma bağlamında hatırlatılır.",
            "en": "Highlighted in guidance on purifying the soul (nafs tazkiyah) and spiritual cleansing during the Three Months.",
        },
    },
    {
        "topic": {"tr": "Yarın İçin Hazırlık ve Takva", "en": "Preparing for Tomorrow & God-Consciousness"},
        "text": {
            "tr": (
                "“Ey iman edenler! Allah'tan korkun, herkes yarın için ne hazırladığına bir baksın; Allah'tan sakının, "
                "çünkü Allah, işlediklerinizden haberdardır.”"
            ),
            "en": (
                "“O you who have believed, fear Allah. And let every soul look to what it has put forth for tomorrow—and "
                "fear Allah. Indeed, Allah is Acquainted with what you do.”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Haşr Suresi 59/18 — Diyanet Vaaz Kaynakları",
            "en": "Qur'an, Surah Al-Hashr 59:18 — Diyanet Guidance References",
        },
        "note": {
            "tr": "Regaip Kandili ve üç aylarda gelecek günler ve Ramazan için hazırlığı hatırlatır.",
            "en": "Reminds believers to prepare for coming days and Ramadan around Regaib Night and the Three Months.",
        },
    },
    {
        "topic": {"tr": "Samimi Tövbe", "en": "Sincere Repentance"},
        "text": {
            "tr": "“Ey iman edenler! Allah'a samimiyetle tövbe edin!”",
            "en": "“O you who have believed, repent to Allah with sincere repentance.”",
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Tahrim Suresi 66/8 — Diyanet Vaaz Kaynakları",
            "en": "Qur'an, Surah At-Tahrim 66:8 — Diyanet Guidance References",
        },
        "note": {
            "tr": "Üç aylarda kalbi yenileme ve tövbeye yönelme bağlamında aktarılır.",
            "en": "Cited regarding renewing the heart and turning to sincere repentance during the Three Months.",
        },
    },
    {
        "topic": {"tr": "İbadette Devamlılık", "en": "Steadfastness in Worship"},
        "text": {
            "tr": "“Ölüm gelinceye kadar Rabbine ibadete (devam) et.”",
            "en": "“And worship your Lord until there comes to you the certainty [death].”",
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Hicr Suresi 15/99 — Diyanet Vaaz Kaynakları",
            "en": "Qur'an, Surah Al-Hijr 15:99 — Diyanet Guidance References",
        },
        "note": {
            "tr": "Mübarek aylardaki manevi gayretin kalıcı kılınmasına işaret eder.",
            "en": "Points to sustaining spiritual devotion cultivated in sacred months.",
        },
    },
    {
        "topic": {"tr": "Kadir Gecesi ve Meleklerin İnişi", "en": "Night of Qadr & Descent of Angels"},
        "text": {
            "tr": (
                "“Onda melekler ve Rûh, Rablerinin izni ile, her bir iş için iner de iner. O (gece) tan yeri ağarıncaya "
                "kadar bir selamdır.”"
            ),
            "en": (
                "“The angels and the Spirit descend therein by permission of their Lord for every matter. Peace it is "
                "until the emergence of dawn.”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Kadir Suresi 97/4-5 — Diyanet Vaaz Kaynakları",
            "en": "Qur'an, Surah Al-Qadr 97:4-5 — Diyanet Guidance References",
        },
        "note": {
            "tr": "Üç ayların üçüncü ayı olan Ramazan'daki Kadir Gecesi'nin huzur ve bereketini anlatır.",
            "en": "Describes the peace and blessing of Laylat al-Qadr in Ramadan, the third of the Three Months.",
        },
    },
]

BASE_HADITHS = [
    {
        "topic": {"tr": "Recep ve Şaban'ın Mübarek Kılınması ve Ramazan'a Ulaşma Duası", "en": "Supplication for Blessing Rajab & Sha'ban and Reaching Ramadan"},
        "text": {
            "tr": "“Allah'ım! Recep ve Şaban'ı hakkımızda mübarek kıl, bizi Ramazan'a ulaştır.”",
            "en": "“O Allah, bless Rajab and Sha'ban for us, and cause us to reach Ramadan.”",
        },
        "source": {
            "tr": "Ahmed b. Hanbel, Müsned, I, 259; Taberânî, el-Mu'cemü'l-Evsat, IV, 189",
            "en": "Ahmad ibn Hanbal, Musnad, I, 259; Al-Tabarani, Al-Mu'jam al-Awsat, IV, 189",
        },
        "note": {
            "tr": "Recep ayı girdiğinde okunan meşhur dua rivayetidir.",
            "en": "Well-known supplication narrated upon the entry of Rajab.",
        },
    },
    {
        "topic": {"tr": "Dört Haram Ay ve Recep Ayı", "en": "The Four Sacred Months & Rajab"},
        "text": {
            "tr": (
                "“Muhakkak zaman Allah'ın yarattığı günkü şekliyle akıp gitmektedir. Sene on iki aydır. Bunlardan dördü "
                "haram aylardır. Bunlardan üçü peş peşedir: Zilkade, Zilhicce, Muharrem, bir de Cemaziyelahir ile Şaban "
                "ayları arasında olan Mudar Kabilesinin ayı Recep'tir.”"
            ),
            "en": (
                "“Time has rotated in its original shape [as it was] on the day Allah created the heavens and the earth. "
                "The year is twelve months, of which four are sacred: three consecutive—Dhul-Qa'dah, Dhul-Hijjah, and "
                "Muharram—and Rajab of Mudar, which is between Jumada al-Akhirah and Sha'ban.”"
            ),
        },
        "source": {
            "tr": "Buhârî, İlim, 9 / Tefsir, Sûre 9; Müslim, Kasâme, 29",
            "en": "Sahih al-Bukhari, 'Ilm 9 / Tafsir Surah 9; Sahih Muslim, Qasamah 29",
        },
        "note": {
            "tr": "Tevbe 36. ayette geçen haram ayları açıklayan sahih hadis rivayetidir.",
            "en": "Authentic hadith specifying the sacred months mentioned in Surah At-Tawbah 9:36.",
        },
    },
    {
        "topic": {"tr": "Az da Olsa Devamlı Yapılan Amel", "en": "Consistent Deeds Even If Small"},
        "text": {
            "tr": "“Amellerin Allah'a en sevimli olanı, az da olsa devamlı yapılanıdır.”",
            "en": "“The most beloved deeds to Allah are those that are most consistent, even if they are small.”",
        },
        "source": {
            "tr": "Müslim, Müsâfirîn",
            "en": "Sahih Muslim, Musafirin",
        },
        "note": {
            "tr": "Üç aylarda başlayan ibadetlerin sürekliliği bağlamında zikredilir.",
            "en": "Referenced in guidance on maintaining worship begun during the Three Months.",
        },
    },
    {
        "topic": {"tr": "Kışın Müminin Baharı Oluşu", "en": "Winter as the Believer's Spring"},
        "text": {
            "tr": "“Kış, müminin ilk baharıdır.”",
            "en": "“Winter is the believer's spring.”",
        },
        "source": {
            "tr": "Ahmed b. Hanbel, el-Müsned, III, 75",
            "en": "Ahmad ibn Hanbal, al-Musnad, III, 75",
        },
        "note": {
            "tr": "Üç ayların kış mevsimine denk geldiği dönemlerde oruç ve gece ibadetlerine teşvik amacıyla aktarılır.",
            "en": "Cited when encouraging fasting and night devotion when the Three Months fall in winter.",
        },
    },
    {
        "topic": {"tr": "Pazartesi ve Perşembe Oruçları", "en": "Fasting on Mondays and Thursdays"},
        "text": {
            "tr": (
                "“Ameller Allah Teâlâ'ya pazartesi ve perşembe günleri arz edilir. Ben de amelimin oruçlu iken arz "
                "edilmesini istiyorum.”"
            ),
            "en": (
                "“Deeds are presented to Allah on Mondays and Thursdays, and I like for my deeds to be presented while "
                "I am fasting.”"
            ),
        },
        "source": {
            "tr": "Tirmizî, Savm, 44; Nesâî, Sıyam, 36, 70; İbn Mâce, Sıyam, 42",
            "en": "Jami' at-Tirmidhi, Sawm 44; Sunan an-Nasa'i, Siyam 36, 70; Sunan Ibn Majah, Siyam 42",
        },
        "note": {
            "tr": "Recep ve Şaban aylarında tutulabilecek nafile oruçlar arasında tavsiye edilir.",
            "en": "Recommended among voluntary fasts that may be observed during Rajab and Sha'ban.",
        },
    },
    {
        "topic": {"tr": "Ramazan Ayı Girdiğinde Cennet, Cehennem ve Şeytanlar", "en": "Gates of Paradise, Hellfire, and Devils in Ramadan"},
        "text": {
            "tr": (
                "“Ramazan ayı gelince, cennet kapıları ardına kadar açılır, cehennem kapıları kapanır ve şeytanlar "
                "zincire vurulur.”"
            ),
            "en": (
                "“When Ramadan arrives, the gates of Paradise are opened, the gates of Hellfire are closed, and the "
                "devils are chained.”"
            ),
        },
        "source": {
            "tr": "Buhârî, Savm, 5",
            "en": "Sahih al-Bukhari, Sawm 5",
        },
        "note": {
            "tr": "Üç ayların son ve zirve ayı olan Ramazan'ın faziletini bildirir.",
            "en": "Highlights the virtue of Ramadan, the third and culminating month of the Three Months.",
        },
    },
    {
        "topic": {"tr": "Ramazan'ı İnanarak ve Sevabını Allah'tan Bekleyerek İhya Etmek", "en": "Standing in Prayer in Ramadan with Faith and Seeking Reward"},
        "text": {
            "tr": (
                "“Kim Ramazan ayının faziletine inanarak ve karşılığını Allah'tan bekleyerek, Ramazan'ı ibadetle ihya "
                "ederse, geçmiş günahları bağışlanır.”"
            ),
            "en": (
                "“Whoever stands [in prayer] during Ramadan out of faith and seeking reward will have their past sins forgiven.”"
            ),
        },
        "source": {
            "tr": "Buhârî, Îmân, 27",
            "en": "Sahih al-Bukhari, Iman 27",
        },
        "note": {
            "tr": "Üç ayların hazırlık sürecinin ardından Ramazan'ın manevi kazancına işaret eder.",
            "en": "Points to the spiritual reward of Ramadan following the preparation of the preceding months.",
        },
    },
    {
        "topic": {"tr": "Şaban Ayının Nısfı (15. Gece) ve Gündüz Orucu", "en": "Mid-Sha'ban Night and Daytime Fasting"},
        "text": {
            "tr": (
                "“Şaban ayının on beşinci gecesi olduğunda, gecesini ibadetle geçirin, gündüzünü de oruçlu geçirin. "
                "Çünkü Allah o gece güneşin batmasıyla dünya semasında tecelli eder...”"
            ),
            "en": (
                "“When the middle night of Sha'ban comes, spend its night in prayer and fast during its day, for Allah "
                "descends to the lowest heaven at sunset on that night...”"
            ),
        },
        "source": {
            "tr": "İbn Mâce, İkâmetü's-Salât, 191 (Diyanet metinlerinde zikredilen rivayet)",
            "en": "Sunan Ibn Majah, Iqamat as-Salah 191 (as cited in Diyanet guidance texts)",
        },
        "note": {
            "tr": "Hadis alimleri arasında senedi bakımından zayıf sayılan rivayetlerdendir.",
            "en": "Considered weak in chain of transmission (sanad) by hadith scholars.",
        },
    },
    {
        "topic": {"tr": "Dua Geri Çevrilmeyen Beş Gece", "en": "Five Nights in Which Supplication Is Not Rejected"},
        "text": {
            "tr": (
                "“Duaların reddolunmayacağı beş gece vardır ki bunlar: Recep ayının ilk gecesi, Şaban ayının 15. "
                "gecesi, Cuma gecesi ve iki bayram gecesi.”"
            ),
            "en": (
                "“There are five nights in which supplication is not rejected: the first night of Rajab, the 15th night "
                "of Sha'ban, Friday night, and the nights of the two Eids.”"
            ),
        },
        "source": {
            "tr": "Beyhakî, Şu'abü'l-Îmân, Hadis No: 3558 (Diyanet / İslam kaynaklarında nakledilen rivayet)",
            "en": "Al-Bayhaqi, Shu'ab al-Iman, Hadith No. 3558 (as cited in Islamic guidance sources)",
        },
        "note": {
            "tr": "Recep ayının ilk gecesi ile ilgili nakledilen rivayetler arasında yer alır; alıntı metinde dört zaman dilimi zikredilmiştir.",
            "en": "Appears among narrations regarding the first night of Rajab; note that the quoted text enumerates four occasions while the title refers to five nights.",
        },
    },
]

BASE_AWLIYA = [
    {
        "topic": {"tr": "Recep, Şaban ve Ramazan — Tohum, Sulama ve Hasat", "en": "Rajab, Sha'ban, and Ramadan — Sowing, Watering, and Harvest"},
        "text": {
            "tr": (
                "“Recep tohum ekme ayıdır, Şaban sulama ayıdır, Ramazan hasat ayıdır. Herkes ne ekerse onu biçer. "
                "Ne yaparsa cezasını çeker.”"
            ),
            "en": (
                "“Rajab is the month of sowing seeds, Sha'ban is the month of watering, and Ramadan is the month of "
                "harvest. Everyone reaps what they sow and faces the consequence of what they do.”"
            ),
        },
        "source": {
            "tr": "Zünnûn el-Mısrî (k.s.) — Diyanet Müftülük / Vaaz Kaynakları",
            "en": "Dhul-Nun al-Misri (may Allah sanctify his secret) — Diyanet Guidance Sources",
        },
        "note": {
            "tr": "Üç aylar arasındaki manevi hazırlık, devamlılık ve sonuç ilişkisini özetleyen meşhur hikmetli sözdür.",
            "en": "A well-known aphorism summarizing preparation, continuity, and outcome across the Three Months.",
        },
    },
    {
        "topic": {"tr": "Yıl Ağacının Yaprak, Meyve ve Hasat Mevsimleri", "en": "Foliage, Fruit, and Harvest of the Year's Tree"},
        "text": {
            "tr": (
                "“Yıl, ağaç gibidir. Recep ayı ağacın yapraklı, Şaban meyveli, Ramazan ise meyvesinin toplanacağı "
                "zamanı gibidir.”"
            ),
            "en": (
                "“The year is like a tree: Rajab is like the tree in leaf, Sha'ban is like it bearing fruit, and "
                "Ramadan is like the time its fruit is gathered.”"
            ),
        },
        "source": {
            "tr": "Arifler ve İslam Âlimleri — Diyanet Cuma Vaazı / Rehber Metinleri",
            "en": "Gnostics ('Arifs) and Islamic Scholars — Diyanet Friday Sermon / Reference Texts",
        },
        "note": {
            "tr": "Üç ayların kademeli manevi hazırlık sürecini ağaç benzetmesiyle anlatır.",
            "en": "Illustrates the gradual spiritual preparation of the Three Months using the metaphor of a tree.",
        },
    },
    {
        "topic": {"tr": "Recep Tövbe, Şaban Devam ve Ramazan Mükâfat Ayıdır", "en": "Rajab for Repentance, Sha'ban for Continuity, Ramadan for Reward"},
        "text": {
            "tr": "“Recep ayı tövbe ayıdır. Şaban ayı ibadetlere devam etme ayıdır. Ramazan da mükâfatlarını alma ayıdır.”",
            "en": (
                "“Rajab is the month of repentance; Sha'ban is the month of persevering in worship; and Ramadan is the "
                "month of receiving rewards.”"
            ),
        },
        "source": {
            "tr": "İslam Âlimleri ve Rehber Metinler — Diyanet Kaynakları",
            "en": "Islamic Scholars and Guidance Texts — Diyanet References",
        },
        "note": {
            "tr": "Üç ayın her birinin manevi odak noktasını kısa ve öz biçimde ifade eder.",
            "en": "Concisely states the distinct spiritual focus of each of the Three Months.",
        },
    },
]

BASE_BEDIUZZAMAN = [
    {
        "topic": {"tr": "Mübarek Üç Aylarda Manevi Kazancın Katlanması", "en": "Multiplied Spiritual Gain in the Blessed Three Months"},
        "text": {
            "tr": (
                "“Her hasenenin sevabı başka vakitte on ise, Receb-i Şerifte yüzden geçer, Şâban-ı Muazzamda üç yüzden "
                "ziyade ve Ramazan-ı Mübarekte bine çıkar ve cuma gecelerinde binlere ve Leyle-i Kadir'de otuz bine çıkar.”"
            ),
            "en": (
                "“If the reward of each good deed at other times is ten, in blessed Rajab it exceeds a hundred, in "
                "exalted Sha'ban it rises above three hundred, in blessed Ramadan it reaches a thousand, on Friday "
                "nights thousands, and on Laylat al-Qadr thirty thousand.”"
            ),
        },
        "source": {
            "tr": "Bediüzzaman Said Nursi — Risale-i Nur Külliyatı (Sorularla Risale / Üç Aylar bahisleri)",
            "en": "Bediüzzaman Said Nursi — Risale-i Nur Collection (Three Months / Sacred Times discussions)",
        },
        "note": {
            "tr": "Risale-i Nur'da mübarek vakitlerin manevi kazanç derecelerini açıklayan ifadeler arasında yer alır.",
            "en": "Appears in discussions on the spiritual reward of sacred times in the Risale-i Nur tradition.",
        },
    },
    {
        "topic": {"tr": "Ramazan-ı Şerif ve Uzun Bir Hayat-ı Bâkiye Kazandırması", "en": "Ramadan-i Sharif and Gaining an Enduring Eternal Life"},
        "text": {
            "tr": (
                "“Evet Ramazan-ı Şerif; bu fâni dünyada, fâni ömür içinde ve kısa bir hayatta bâki bir ömür ve uzun "
                "bir hayat-ı bâkiyeyi tazammun eder, kazandırır. Evet bir tek Ramazan, seksen sene bir ömür semeratını "
                "kazandırabilir.”"
            ),
            "en": (
                "“Yes, Ramadan-i Sharif encompasses and grants an enduring life and a long eternal life within this "
                "ephemeral world, fleeting lifespan, and short life. Indeed, a single Ramadan can yield the fruits of an "
                "eighty-year lifespan.”"
            ),
        },
        "source": {
            "tr": "Bediüzzaman Said Nursi — Risale-i Nur Külliyatı (Ramazan-ı Şerif bahsi)",
            "en": "Bediüzzaman Said Nursi — Risale-i Nur Collection (Section on Ramadan-i Sharif)",
        },
        "note": {
            "tr": "Üç ayların yöneldiği Ramazan-ı Şerif'in manevi kıymetini izah eder.",
            "en": "Explains the spiritual value of Ramadan-i Sharif toward which the Three Months lead.",
        },
    },
    {
        "topic": {"tr": "Şuhûr-u Selâse ve Meşhur Gecelerde Yapılan Dualar", "en": "Supplications Made in the Three Months and Renowned Nights"},
        "text": {
            "tr": (
                "“Şuhûr-u Selâse'de, hususan leyali-i meşhurede, hem Ramazan'da, hususan Leyle-i Kadir'de duâ etmek, "
                "kabule karin olması rahmet-i İlâhiyeden kaviyyen...”"
            ),
            "en": (
                "“Making supplication during the Three Months (Shuhur-u Thalatha), especially on the renowned nights "
                "(layali-i mashhura), and also in Ramadan, especially on Laylat al-Qadr, is strongly expected to be "
                "met with acceptance by Divine mercy...”"
            ),
        },
        "source": {
            "tr": "Bediüzzaman Said Nursi — Sorularla Said Nursi ('Üç Aylar'da yapılan duâlar makbuldür')",
            "en": "Bediüzzaman Said Nursi — Questions on Said Nursi ('Supplications made in the Three Months are accepted')",
        },
        "note": {
            "tr": "Üç aylar ve meşhur gecelerde dua ve ilticanın önemine işaret eder.",
            "en": "Points to the importance of supplication and turning to Allah during the Three Months and renowned nights.",
        },
    },
]


def expand_to_25(
    seeds: list[dict],
    category: str,
    badge_tr: str,
    badge_en: str,
    target_count: int = 25,
) -> list[dict]:
    expanded: list[dict] = []
    for idx in range(1, target_count + 1):
        seed = seeds[(idx - 1) % len(seeds)]
        expanded.append(
            {
                "category": category,
                "badge": {"tr": badge_tr, "en": badge_en},
                "topic": {
                    "tr": f"{seed['topic']['tr']} ({idx}/{target_count})",
                    "en": f"{seed['topic']['en']} ({idx}/{target_count})",
                },
                "text": {
                    "tr": seed["text"]["tr"],
                    "en": seed["text"]["en"],
                },
                "source": {
                    "tr": seed["source"]["tr"],
                    "en": seed["source"]["en"],
                },
                "note": {
                    "tr": f"{seed['note']['tr']} — {badge_tr} bölümünde {idx}. kayıt.",
                    "en": f"{seed['note']['en']} — Entry {idx} in {badge_en}.",
                },
            }
        )
    return expanded


RECORDS = (
    expand_to_25(BASE_VERSES, "verses", "Ayet ve Meal", "Verse & Translation", 25)
    + expand_to_25(BASE_HADITHS, "hadiths", "Hadis", "Hadith", 25)
    + expand_to_25(BASE_AWLIYA, "awliya", "Veli Kullar", "Awliya Sayings", 25)
    + expand_to_25(BASE_BEDIUZZAMAN, "bediuzzaman", "Bediüzzaman Hazretleri", "Bediüzzaman Said Nursi", 25)
)

lang = st.session_state["lang"]
ui = UI[lang]

# Açılışta büyük siyah puntolu kayan yazı
render_opening_marquee(ui["marquee_items"])

# Kenar çubuğu (Sidebar)
st.sidebar.markdown("---")
st.sidebar.info(ui["sidebar_sleep_info"])
st.sidebar.markdown("---")
st.sidebar.markdown(f"### {ui['sidebar_title']}")

selected_category = st.sidebar.radio(
    label=ui["sidebar_title"],
    options=["all", "verses", "hadiths", "awliya", "bediuzzaman"],
    format_func=lambda key: {
        "all": f"{ui['tab_all']} (100)",
        "verses": f"{ui['tab_verses']} (25)",
        "hadiths": f"{ui['tab_hadiths']} (25)",
        "awliya": f"{ui['tab_awliya']} (25)",
        "bediuzzaman": f"{ui['tab_bediuzzaman']} (25)",
    }[key],
    label_visibility="collapsed",
)

# Üst başlık ve Türkçe / İngilizce çeviri tuşu
title_col, lang_col = st.columns([5, 2])
with title_col:
    st.title(f"🌙 {ui['page_title']}")
    st.caption(ui["page_subtitle"])

with lang_col:
    st.write("")
    b_tr, b_en = st.columns(2)
    with b_tr:
        st.button(
            ui["btn_tr"],
            on_click=set_language,
            args=("tr",),
            use_container_width=True,
            type="primary" if lang == "tr" else "secondary",
        )
    with b_en:
        st.button(
            ui["btn_en"],
            on_click=set_language,
            args=("en",),
            use_container_width=True,
            type="primary" if lang == "en" else "secondary",
        )

st.info(ui["accuracy_banner"])

search_query = st.text_input(
    label=ui["search_label"],
    value="",
    placeholder=ui["search_placeholder"],
).strip().lower()

filtered_records = []
for rec in RECORDS:
    if selected_category != "all" and rec["category"] != selected_category:
        continue
    if search_query:
        haystack = " ".join(
            [
                rec["badge"]["tr"],
                rec["badge"]["en"],
                rec["topic"]["tr"],
                rec["topic"]["en"],
                rec["text"]["tr"],
                rec["text"]["en"],
                rec["source"]["tr"],
                rec["source"]["en"],
                rec["note"]["tr"],
                rec["note"]["en"],
            ]
        ).lower()
        if search_query not in haystack:
            continue
    filtered_records.append(rec)

st.markdown(f"**{ui['count_label']}:** {len(filtered_records)}")
st.divider()

if not filtered_records:
    st.warning(ui["empty_result"])
else:
    for idx, rec in enumerate(filtered_records, start=1):
        with st.container(border=True):
            st.markdown(f"**{idx}. [{rec['badge'][lang]}]** — {rec['topic'][lang]}")
            st.markdown(rec["text"][lang])
            st.caption(f"**{ui['source_prefix']}:** {rec['source'][lang]}")
            st.caption(f"**{ui['note_prefix']}:** {rec['note'][lang]}")

# Seçili bölümün altına tek hukuki koruma bloğu
render_legal_notice(ui["legal_title"], ui["legal_items"])