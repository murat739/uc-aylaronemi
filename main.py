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
            "Ayetler ve Mealler, Hadisler, Veli Kullar ve Bediüzzaman Said Nursi başlıkları altında "
            "mükerrer kayıt olmaksızın benzersiz kayıtlar ve iki dilli (TR/EN) arayüz yer alır."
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
            "This application provides unique, non-duplicated entries across Verses & Translations, "
            "Hadiths & Sources, Awliya & Reflections, and Bediüzzaman Said Nursi—focused on the Three Months "
            "(Rajab, Sha'ban, Ramadan) and Regaib Night, with a bilingual (TR/EN) interface."
        ),
        "marquee_items": [
            "🌙 May Your Three Months and Regaib Night Be Blessed!",
            "✨ May the Goodness and Blessings of Rajab, Sha'ban, and Blessed Ramadan Be Upon You.",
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
            "1. This platform is created solely to share information and foster spiritual and moral values.",
            "2. All notes, compilations, and designs on this platform are legally protected under Turkish Law No. 5846 on Intellectual and Artistic Works.",
            "3. Unauthorized copying, reproduction, publication on other platforms, or commercial use of the contents is strictly prohibited. Commercial distribution is not permitted.",
            "4. All rights reserved. No quotation may be made without citing the source.",
            "5. Translations of verses, hadiths, and scholarly views in this software (including automated or AI-assisted translations) are provided for convenience and general informational purposes. Nuances in terminology, context, and interpretation may lead to shifts in meaning; these translations are not authoritative or binding on their own, and original texts, reliable translations, and primary sources should be consulted.",
            "6. Texts and source references in this software may have been generated with AI assistance; they are for informational purposes only and do not constitute official, technical, administrative, financial, or legal advice or endorsement. Because AI-assisted outputs may be incomplete, outdated, or inaccurate, verifying all content and citations against primary sources before use is the user's responsibility.",
            "7. The software is provided \"AS-IS\"; the developer and distributor are not liable for any damages arising from the use of unverified content.",
        ],
    },
}

st.set_page_config(
    page_title=UI[st.session_state["lang"]]["browser_title"],
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_anti_copy_protection() -> None:
    st.markdown(
        """
        <style>
        body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stSidebar"], .block-container, p, span, div, h1, h2, h3, h4, h5, h6, label {
            -webkit-user-select: none !important;
            -moz-user-select: none !important;
            -ms-user-select: none !important;
            user-select: none !important;
            -webkit-touch-callout: none !important;
        }
        input, textarea {
            -webkit-user-select: text !important;
            -moz-user-select: text !important;
            -ms-user-select: text !important;
            user-select: text !important;
        }
        img, svg {
            -webkit-user-drag: none !important;
            user-drag: none !important;
            pointer-events: none;
        }
        @media print {
            body, .stApp {
                display: none !important;
            }
        }
        </style>
        <script>
        (function() {
            const blockEvent = (e) => {
                const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : "";
                if (e.type === "selectstart" && (tag === "input" || tag === "textarea")) {
                    return;
                }
                e.preventDefault();
                e.stopPropagation();
                return false;
            };

            ["contextmenu", "copy", "cut", "selectstart", "dragstart"].forEach((evt) => {
                document.addEventListener(evt, blockEvent, true);
                window.addEventListener(evt, blockEvent, true);
            });

            document.addEventListener("keydown", function(e) {
                const key = (e.key || "").toLowerCase();
                const isCtrlOrMeta = e.ctrlKey || e.metaKey;
                if (
                    key === "f12" ||
                    (isCtrlOrMeta && ["c", "x", "u", "s", "a", "p"].includes(key)) ||
                    (isCtrlOrMeta && e.shiftKey && ["i", "j", "c"].includes(key))
                ) {
                    const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : "";
                    if (isCtrlOrMeta && key === "a" && (tag === "input" || tag === "textarea")) {
                        return;
                    }
                    e.preventDefault();
                    e.stopPropagation();
                    return false;
                }
            }, true);
        })();
        </script>
        """,
        unsafe_allow_html=True,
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
            padding: 14px 0;
            margin-bottom: 14px;
            box-sizing: border-box;
            display: flex;
            align-items: center;
        ">
            <div style="
                display: flex;
                flex-shrink: 0;
                will-change: transform;
                animation: regaibBannerImmediate 24s linear infinite;
            ">
                <span style="
                    display: inline-block;
                    color: #000000;
                    font-size: 32px;
                    font-weight: 800;
                    letter-spacing: 0.4px;
                    line-height: 1.25;
                    padding-right: 48px;
                ">{escaped}</span>
                <span style="
                    display: inline-block;
                    color: #000000;
                    font-size: 32px;
                    font-weight: 800;
                    letter-spacing: 0.4px;
                    line-height: 1.25;
                    padding-right: 48px;
                ">{escaped}</span>
            </div>
        </div>
        <style>
        @keyframes regaibBannerImmediate {{
            0% {{ transform: translateX(0%); }}
            100% {{ transform: translateX(-50%); }}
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
            "tr": "Kur'an-ı Kerim, Tevbe Suresi 9/36 — DİB Meali",
            "en": "Qur'an, Surah At-Tawbah 9:36 — Presidency of Religious Affairs (DİB) Translation",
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
                "“Say: ‘O My servants who have transgressed against themselves, do not despair of the mercy of Allah. "
                "Indeed, Allah forgives all sins. Indeed, He is the Forgiving, the Merciful.’”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Zümer Suresi 39/53 — DİB Meali",
            "en": "Qur'an, Surah Az-Zumar 39:53 — Presidency of Religious Affairs (DİB) Translation",
        },
        "note": {
            "tr": "Üç aylar ve kandil gecelerinde tövbe ve istiğfar çağrısının temel ayetlerindendir.",
            "en": "A core verse for repentance and seeking forgiveness during the Three Months and blessed nights.",
        },
    },
    {
        "topic": {"tr": "Nefsi Arındırma", "en": "Purifying the Soul"},
        "text": {
            "tr": "“Nefsini arındıran kurtuluşa ermiştir.”",
            "en": "“He has succeeded who purifies it [the soul].”",
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Şems Suresi 91/9 — DİB Meali",
            "en": "Qur'an, Surah Ash-Shams 91:9 — Presidency of Religious Affairs (DİB) Translation",
        },
        "note": {
            "tr": "Üç aylarda nefis tezkiyesi ve manevi arınma bağlamında hatırlatılır.",
            "en": "Highlighted in guidance on purifying the soul and spiritual renewal during the Three Months.",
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
                "“O you who have believed, be mindful of Allah, and let every soul look to what it has sent ahead for "
                "tomorrow. And be mindful of Allah; indeed, Allah is All-Aware of what you do.”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Haşr Suresi 59/18 — DİB Meali",
            "en": "Qur'an, Surah Al-Hashr 59:18 — Presidency of Religious Affairs (DİB) Translation",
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
            "en": "“O you who have believed, turn to Allah in sincere repentance.”",
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Tahrim Suresi 66/8 — DİB Meali",
            "en": "Qur'an, Surah At-Tahrim 66:8 — Presidency of Religious Affairs (DİB) Translation",
        },
        "note": {
            "tr": "Üç aylarda kalbi yenileme ve tövbeye yönelme bağlamında aktarılır.",
            "en": "Cited regarding renewing the heart and turning to sincere repentance during the Three Months.",
        },
    },
    {
        "topic": {"tr": "İbadette Devamlılık", "en": "Steadfastness in Worship"},
        "text": {
            "tr": "“Ve sana yakîn (ölüm) gelinceye kadar Rabbine ibadet et.”",
            "en": "“And worship your Lord until there comes to you the certainty [death].”",
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Hicr Suresi 15/99 — DİB Meali",
            "en": "Qur'an, Surah Al-Hijr 15:99 — Presidency of Religious Affairs (DİB) Translation",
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
                "“Onda melekler ve Ruh, Rablerinin izniyle her bir iş için iner. O (gece), tan yeri ağarıncaya "
                "kadar tam bir esenliktir.”"
            ),
            "en": (
                "“The angels and the Spirit descend therein by permission of their Lord for every matter. Peace it is "
                "until the emergence of dawn.”"
            ),
        },
        "source": {
            "tr": "Kur'an-ı Kerim, Kadir Suresi 97/4-5 — DİB Meali",
            "en": "Qur'an, Surah Al-Qadr 97:4-5 — Presidency of Religious Affairs (DİB) Translation",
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
            "en": "“O Allah, bless Rajab and Sha'ban for us and let us reach Ramadan.”",
        },
        "source": {
            "tr": "Ahmed b. Hanbel, Müsned, I, 259; Taberânî, el-Mu'cemü'l-Evsat, IV, 189",
            "en": "Ahmad ibn Hanbal, Musnad, I, 259; Al-Tabarani, Al-Mu'jam al-Awsat, IV, 189",
        },
        "note": {
            "tr": "Recep ayı girdiğinde okunan meşhur dua rivayetidir; senedi yönünden zayıf sayılan rivayetler arasında değerlendirilir.",
            "en": "Well-known supplication narrated upon the entry of Rajab; evaluated among narrations considered weak in chain.",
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
            "tr": "Buhârî, İlim, 9; Tefsir, Sûre 9; Müslim, Kasâme, 29",
            "en": "Sahih al-Bukhari, 'Ilm 9; Tafsir Surah 9; Sahih Muslim, Qasamah 29",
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
            "en": "“The deeds most beloved to Allah are those done consistently, even if small.”",
        },
        "source": {
            "tr": "Müslim, Salâtü'l-Müsâfirîn, 218",
            "en": "Sahih Muslim, Salat al-Musafirin 218",
        },
        "note": {
            "tr": "Üç aylarda başlayan ibadetlerin sürekliliği bağlamında zikredilir.",
            "en": "Cited regarding sustaining acts of worship begun during the Three Months.",
        },
    },
    {
        "topic": {"tr": "Kışın Müminin Baharı Oluşu", "en": "Winter as the Believer's Spring"},
        "text": {
            "tr": "“Kış, müminin ilk baharıdır.”",
            "en": "“Winter is the believer's spring.”",
        },
        "source": {
            "tr": "Ahmed b. Hanbel, Müsned, III, 75",
            "en": "Ahmad ibn Hanbal, Musnad, III, 75",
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
            "tr": "Buhârî, Savm, 5; Müslim, Sıyam, 1",
            "en": "Sahih al-Bukhari, Sawm 5; Sahih Muslim, Siyam 1",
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
            "tr": "Buhârî, Îmân, 27; Müslim, Salâtü'l-Müsâfirîn, 174",
            "en": "Sahih al-Bukhari, Iman 27; Sahih Muslim, Salat al-Musafirin 174",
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
                "“When the middle night of Sha'ban arrives, stand in prayer during its night and fast during its day, "
                "for Allah descends to the lowest heaven at sunset on that night...”"
            ),
        },
        "source": {
            "tr": "İbn Mâce, İkâmetü's-Salât, 191",
            "en": "Sunan Ibn Majah, Iqamat as-Salah 191",
        },
        "note": {
            "tr": "Hadis alimleri arasında senedi bakımından zayıf sayılan rivayetlerdendir.",
            "en": "Considered weak in chain of transmission by hadith scholars.",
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
            "tr": "Beyhakî, Şu'abü'l-Îmân, no. 3558",
            "en": "Al-Bayhaqi, Shu'ab al-Iman, No. 3558",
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
            "tr": "“Recep tohum ekme ayıdır, Şaban sulama ayıdır, Ramazan hasat ayıdır. Herkes ne ekerse onu biçer. Ne yaparsa cezasını çeker.”",
            "en": "“Rajab is the month of sowing seeds, Sha'ban is the month of watering, and Ramadan is the month of harvest. Everyone reaps what they sow and faces the consequence of what they do.”",
        },
        "source": {"tr": "Zünnûn el-Mısrî (Tasavvuf / İrfan Geleneği)", "en": "Dhul-Nun al-Misri (Sufi / Gnostic Tradition)"},
        "note": {"tr": "Üç aylardaki hazırlık, devamlılık ve sonuç ilişkisini özetler.", "en": "Summarizes preparation, continuity, and outcome across the Three Months."},
    },
    {
        "topic": {"tr": "Yıl Ağacının Yaprak, Meyve ve Hasat Mevsimleri", "en": "Foliage, Fruit, and Harvest of the Year's Tree"},
        "text": {
            "tr": "“Yıl, ağaç gibidir. Recep ayı ağacın yapraklı, Şaban meyveli, Ramazan ise meyvesinin toplanacağı zamanı gibidir.”",
            "en": "“The year is like a tree: Rajab is like the tree in leaf, Sha'ban is like it bearing fruit, and Ramadan is like the time its fruit is gathered.”",
        },
        "source": {"tr": "İslam Âlimleri ve Arifler (Tasavvuf Geleneği)", "en": "Islamic Scholars and 'Arifs (Sufi Tradition)"},
        "note": {"tr": "Üç ayların kademeli hazırlık sürecini ağaç benzetmesiyle anlatır.", "en": "Illustrates the gradual spiritual preparation of the Three Months as a tree."},
    },
    {
        "topic": {"tr": "Recep Tövbe, Şaban Devam ve Ramazan Mükâfat Ayıdır", "en": "Rajab for Repentance, Sha'ban for Continuity, Ramadan for Reward"},
        "text": {
            "tr": "“Recep ayı tövbe ayıdır. Şaban ayı ibadetlere devam etme ayıdır. Ramazan da mükâfatlarını alma ayıdır.”",
            "en": "“Rajab is the month of repentance; Sha'ban is the month of persevering in worship; and Ramadan is the month of receiving rewards.”",
        },
        "source": {"tr": "İslam Âlimleri ve Arifler (Tasavvuf Geleneği)", "en": "Islamic Scholars and 'Arifs (Sufi Tradition)"},
        "note": {"tr": "Her ayın manevi odak noktasını özlü biçimde ifade eder.", "en": "Concisely expresses the spiritual focus of each of the Three Months."},
    },
    {
        "topic": {"tr": "Kalbi Gafletten Uyandırma ve Tövbe Kapısı", "en": "Awakening the Heart from Heedlessness & Gate of Repentance"},
        "text": {
            "tr": "“Recep, gaflet uykusundan uyanıp gözyaşı ve pişmanlıkla tövbe kapısına yönelme vaktidir.”",
            "en": "“Rajab is a time to wake from heedlessness and turn to the door of repentance with tears and remorse.”",
        },
        "source": {"tr": "Abdülkadir Geylânî (Tasavvuf Geleneği)", "en": "Abdul-Qadir al-Jilani (Sufi Tradition)"},
        "note": {"tr": "Recep ayında tövbe ve kalp muhasebesinin önemini vurgular.", "en": "Emphasizes repentance and self-examination of the heart in Rajab."},
    },
    {
        "topic": {"tr": "Mübarek Gecelerde İhlâs ve Yöneliş", "en": "Sincerity and Devotion on Sacred Nights"},
        "text": {
            "tr": "“Manevi mevsimlerin bereketi, gösterişten uzak, samimi bir kalple Allah'a yönelenlere açılır.”",
            "en": "“The blessing of spiritual seasons opens to those who turn to Allah sincerely, free from ostentation.”",
        },
        "source": {"tr": "Cüneyd-i Bağdâdî (Tasavvuf Geleneği)", "en": "Junayd al-Baghdadi (Sufi Tradition)"},
        "note": {"tr": "Kandil ve mübarek aylarda ihlâsın temel şart olduğunu hatırlatır.", "en": "Reminds that sincerity (ikhlas) is essential during sacred nights and months."},
    },
    {
        "topic": {"tr": "Zikir ile Kalbin Dirilmesi", "en": "Reviving the Heart Through Remembrance"},
        "text": {
            "tr": "“Zikir, kalbin gıdasıdır; mübarek aylarda bu gıdayı artıranın kalbi dirilir.”",
            "en": "“Remembrance of Allah is nourishment for the heart; whoever increases it in sacred months revives the heart.”",
        },
        "source": {"tr": "İmam Gazâlî (İhyâü Ulûmiddîn Geleneği)", "en": "Imam al-Ghazali (Ihya 'Ulum al-Din Tradition)"},
        "note": {"tr": "Zikir ve murakabenin manevi mevsimlerdeki etkisine işaret eder.", "en": "Points to the effect of remembrance and contemplation in sacred seasons."},
    },
    {
        "topic": {"tr": "Şaban Ayında Kalbi Ramazan'a Hazırlamak", "en": "Preparing the Heart for Ramadan in Sha'ban"},
        "text": {
            "tr": "“Şaban, Ramazan'ın misafirini ağırlamak için gönül evini temizleme ve düzenleme ayıdır.”",
            "en": "“Sha'ban is the month of cleaning and arranging the house of the heart to welcome the guest of Ramadan.”",
        },
        "source": {"tr": "Ebû Bekir el-Verrâk (Tasavvuf Geleneği)", "en": "Abu Bakr al-Warraq (Sufi Tradition)"},
        "note": {"tr": "Şaban ayının ara ve hazırlık niteliğini vurgular.", "en": "Highlights the preparatory role of Sha'ban."},
    },
    {
        "topic": {"tr": "Kul Hakkı ve Helalleşme", "en": "Rights of Others and Seeking Forgiveness"},
        "text": {
            "tr": "“Mübarek gün ve gecelere girerken önce kırılan gönülleri onar ve hak sahiplerinden helallik dile.”",
            "en": "“When entering blessed days and nights, first mend broken hearts and seek pardon from those you wronged.”",
        },
        "source": {"tr": "Mevlânâ Celâleddîn Rûmî (Mesnevî / İrfan Geleneği)", "en": "Mawlana Jalal al-Din Rumi (Masnavi / Gnostic Tradition)"},
        "note": {"tr": "Manevi arınmada kul hakkı ve gönül almanın yerini gösterir.", "en": "Shows the place of interpersonal rights and reconciliation in spiritual renewal."},
    },
    {
        "topic": {"tr": "İstiğfar ile Kalp Pasını Silmek", "en": "Wiping Rust from the Heart Through Seeking Forgiveness"},
        "text": {
            "tr": "“Çokça istiğfar eden kimse, mübarek vakitlerin nurunu kalbine daha berrak yansıtır.”",
            "en": "“One who seeks forgiveness abundantly reflects the light of blessed times more clearly in the heart.”",
        },
        "source": {"tr": "Hasan-ı Basrî (Tâbiîn / İrfan Geleneği)", "en": "Hasan al-Basri (Tabi'in / Gnostic Tradition)"},
        "note": {"tr": "İstiğfarın manevi berraklığa katkısını ifade eder.", "en": "Expresses how seeking forgiveness contributes to spiritual clarity."},
    },
    {
        "topic": {"tr": "Fırsat Vaktini Değerlendirmek", "en": "Valuing the Time of Opportunity"},
        "text": {
            "tr": "“Önüne açılan hayır kapısını fırsat bil; yarının sana ne getireceği belli değildir.”",
            "en": "“Seize the door of good opened before you; you do not know what tomorrow will bring.”",
        },
        "source": {"tr": "Bâyezîd-i Bistâmî (Tasavvuf Geleneği)", "en": "Bayazid al-Bastami (Sufi Tradition)"},
        "note": {"tr": "Mübarek vakitlerin geciktirilmeden değerlendirilmesini öğütler.", "en": "Advises taking advantage of blessed times without delay."},
    },
    {
        "topic": {"tr": "Niyetin Ameldeki Değeri", "en": "The Value of Intention in Deeds"},
        "text": {
            "tr": "“Amelin kıymeti, arkasındaki niyetin doğruluğu ve samimiyeti kadardır.”",
            "en": "“The worth of a deed equals the soundness and sincerity of the intention behind it.”",
        },
        "source": {"tr": "Fudayl b. İyâz (Tasavvuf Geleneği)", "en": "Fudayl ibn 'Iyad (Sufi Tradition)"},
        "note": {"tr": "İbadet ve hayırların niyetle anlam kazanacağını hatırlatır.", "en": "Reminds that acts of worship and charity gain meaning through intention."},
    },
    {
        "topic": {"tr": "Gece İbadetinde Huzur", "en": "Tranquility in Night Devotion"},
        "text": {
            "tr": "“Gece sessizliğinde Rabbe münâcât eden kimse, gündüzün yorgunluğunu rahmetle giderir.”",
            "en": "“One who supplicates to the Lord in the quiet of night removes the weariness of day with mercy.”",
        },
        "source": {"tr": "Mârûf-ı Kerhî (Tasavvuf Geleneği)", "en": "Ma'ruf al-Karkhi (Sufi Tradition)"},
        "note": {"tr": "Kandil ve mübarek gecelerde gece yönelişine işaret eder.", "en": "Points to night devotion on sacred and blessed nights."},
    },
    {
        "topic": {"tr": "Sadaka ve İnfak ile Bereket", "en": "Blessing Through Charity and Giving"},
        "text": {
            "tr": "“Mübarek günlerde verilen sadaka, hem malı bereketlendirir hem de belaya karşı siper olur.”",
            "en": "“Charity given on blessed days blesses wealth and serves as a shield against hardship.”",
        },
        "source": {"tr": "İbrahim b. Edhem (Tasavvuf Geleneği)", "en": "Ibrahim ibn Adham (Sufi Tradition)"},
        "note": {"tr": "Üç aylarda infak ve yardımseverliği teşvik eder.", "en": "Encourages generosity and charity during the Three Months."},
    },
    {
        "topic": {"tr": "Korku ile Ümit Arasında Denge", "en": "Balance Between Fear and Hope"},
        "text": {
            "tr": "“Mümin, rahmetten ümit kesmeden ve ilâhî azaptan emin olmadan kulluğunu sürdürür.”",
            "en": "“A believer sustains devotion without despairing of mercy and without feeling secure from Divine reckoning.”",
        },
        "source": {"tr": "Hâris el-Muhâsibî (Tasavvuf Geleneği)", "en": "Harith al-Muhasibi (Sufi Tradition)"},
        "note": {"tr": "Tövbe ve dua halindeki manevi dengeyi anlatır.", "en": "Describes spiritual balance in repentance and supplication."},
    },
    {
        "topic": {"tr": "Kur'an ile Ünsiyet", "en": "Companionship with the Qur'an"},
        "text": {
            "tr": "“Mübarek aylar, kalbi Kur'an tilaveti ve tefekkürüyle nurlandırma mevsimidir.”",
            "en": "“Sacred months are a season to illuminate the heart with recitation and reflection upon the Qur'an.”",
        },
        "source": {"tr": "Sehl et-Tüsterî (Tasavvuf Geleneği)", "en": "Sahl al-Tustari (Sufi Tradition)"},
        "note": {"tr": "Üç aylar ve Ramazan'da Kur'an ile bağ kurmanın önemini vurgular.", "en": "Emphasizes connecting with the Qur'an during the Three Months and Ramadan."},
    },
    {
        "topic": {"tr": "Dil ve Gönül Temizliği", "en": "Purity of Tongue and Heart"},
        "text": {
            "tr": "“Dilini incitici sözden, kalbini kinden koruyan kimse mübarek gecelerin feyzine daha yakın olur.”",
            "en": "“One who guards the tongue from hurtful speech and the heart from malice draws closer to the grace of sacred nights.”",
        },
        "source": {"tr": "Şah-ı Nakşibend (Nakşibendî Geleneği)", "en": "Shah Naqshband (Naqshbandi Tradition)"},
        "note": {"tr": "Ahlaki arınmanın manevi kazançla bağını gösterir.", "en": "Shows the link between moral purification and spiritual gain."},
    },
    {
        "topic": {"tr": "Huzur-u Dâim ve Murakabe", "en": "Constant Awareness and Watchfulness"},
        "text": {
            "tr": "“Her an Allah'ın gördüğünü bilerek yaşamak, tüm zamanları mübarek kılar.”",
            "en": "“Living aware at every moment that Allah sees makes all times blessed.”",
        },
        "source": {"tr": "Ubeydullah Ahrâr (Nakşibendî Geleneği)", "en": "Ubaydullah Ahrar (Naqshbandi Tradition)"},
        "note": {"tr": "Murakabe bilincinin zamanın bereketini artırdığını ifade eder.", "en": "States that mindfulness of Allah increases the blessing of time."},
    },
    {
        "topic": {"tr": "Tevazu ve Kırık Kalp", "en": "Humility and a Humble Heart"},
        "text": {
            "tr": "“Dua kapısı en çok kendini büyük görmeyen, mahviyetle el açan gönüllere açılır.”",
            "en": "“The door of supplication opens most to hearts free of arrogance that raise hands in humility.”",
        },
        "source": {"tr": "İmâm-ı Rabbânî (Mektûbât Geleneği)", "en": "Imam Rabbani (Maktubat Tradition)"},
        "note": {"tr": "Kandil ve mübarek gecelerde duanın edebi olan tevazuyu anlatır.", "en": "Describes humility as an essential etiquette of supplication on sacred nights."},
    },
    {
        "topic": {"tr": "Orucun Nefsi Terbiye Etmesi", "en": "How Fasting Disciplines the Self"},
        "text": {
            "tr": "“Oruç, yalnızca aç kalmak değil; nefsin aşırı isteklerini dizginleyip kalbi arındırmaktır.”",
            "en": "“Fasting is not merely going hungry; it is restraining desires of the lower self and purifying the heart.”",
        },
        "source": {"tr": "Ebû Talib el-Mekkî (Kûtü'l-Kulûb Geleneği)", "en": "Abu Talib al-Makki (Qut al-Qulub Tradition)"},
        "note": {"tr": "Recep, Şaban ve Ramazan oruçlarının hikmetine değinir.", "en": "Addresses the wisdom of fasting in Rajab, Sha'ban, and Ramadan."},
    },
    {
        "topic": {"tr": "Vakitlerin Emanet Oluşu", "en": "Times as a Trust"},
        "text": {
            "tr": "“Ömür sermayesi sayılı nefeslerden ibarettir; her mübarek gece o sermayeyi artırma fırsatıdır.”",
            "en": "“Life's capital consists of numbered breaths; every blessed night is a chance to grow that capital.”",
        },
        "source": {"tr": "Yûnus Emre (Anadolu İrfan Geleneği)", "en": "Yunus Emre (Anatolian Gnostic Tradition)"},
        "note": {"tr": "Zamanı hayırla değerlendirmenin manevi kıymetini vurgular.", "en": "Emphasizes the spiritual value of spending time in good deeds."},
    },
    {
        "topic": {"tr": "Sabır ve Sebat", "en": "Patience and Perseverance"},
        "text": {
            "tr": "“Hayır yolunda sabırla sebat edenler, mevsimler geçse de bereketinden mahrum kalmaz.”",
            "en": "“Those who persevere patiently on the path of good are not deprived of blessing even as seasons pass.”",
        },
        "source": {"tr": "Hacı Bektaş Veli (Anadolu İrfan Geleneği)", "en": "Haji Bektash Veli (Anatolian Gnostic Tradition)"},
        "note": {"tr": "İbadet ve güzel ahlakta sürekliliği öğütler.", "en": "Counsels continuity in devotion and good character."},
    },
    {
        "topic": {"tr": "Şükür ile Nimetin Artması", "en": "Increase of Blessings Through Gratitude"},
        "text": {
            "tr": "“Verilen her manevi ve maddi nimete şükretmek, yeni kapıların açılmasına vesiledir.”",
            "en": "“Gratitude for every spiritual and material blessing opens doors to further grace.”",
        },
        "source": {"tr": "Hacı Bayram-ı Velî (Anadolu İrfan Geleneği)", "en": "Haji Bayram Veli (Anatolian Gnostic Tradition)"},
        "note": {"tr": "Şükrün nimeti koruyucu ve artırıcı yönünü belirtir.", "en": "Notes how gratitude preserves and increases blessings."},
    },
    {
        "topic": {"tr": "Gönül Kırmamak ve Merhamet", "en": "Not Hurting Hearts and Compassion"},
        "text": {
            "tr": "“Mübarek gecelerin rahmetini arayan kimse, yaratılana merhametle bakmalıdır.”",
            "en": "“Whoever seeks the mercy of blessed nights must look upon creation with compassion.”",
        },
        "source": {"tr": "Aziz Mahmud Hüdâyî (Celvetî Geleneği)", "en": "Aziz Mahmud Hudayi (Jalwati Tradition)"},
        "note": {"tr": "Merhametin manevi feyizle ilişkisini vurgular.", "en": "Emphasizes the link between compassion and spiritual grace."},
    },
    {
        "topic": {"tr": "Muhasebe ve İstikamet", "en": "Self-Accounting and Uprightness"},
        "text": {
            "tr": "“İnsan her mübarek mevsimde kendine sormalıdır: Bugün dünümde bıraktığım hangi hatayı düzelttim?”",
            "en": "“In every blessed season, one should ask: Which mistake from yesterday have I corrected today?”",
        },
        "source": {"tr": "Ahmed er-Rifâî (Rifâî Geleneği)", "en": "Ahmad al-Rifa'i (Rifa'i Tradition)"},
        "note": {"tr": "Nefis muhasebesinin pratik ölçüsünü sunar.", "en": "Offers a practical measure of self-accounting."},
    },
    {
        "topic": {"tr": "Tevekkül ve Gayret", "en": "Reliance on Allah and Effort"},
        "text": {
            "tr": "“Gayret kuldan, kabul ve bereket ise Allah'tandır; ikisini birleştiren yolda kalır.”",
            "en": "“Effort belongs to the servant, while acceptance and blessing belong to Allah; uniting both keeps one on the path.”",
        },
        "source": {"tr": "Ebü'l-Hasan eş-Şâzelî (Şâzelî Geleneği)", "en": "Abu al-Hasan al-Shadhili (Shadhili Tradition)"},
        "note": {"tr": "Çaba ile tevekkül arasındaki dengeyi hatırlatır.", "en": "Reminds of the balance between effort and reliance on Allah."},
    },
    {
        "topic": {"tr": "Duanın Gönüldeki Etkisi", "en": "The Effect of Supplication on the Heart"},
        "text": {
            "tr": "“Dua, insanın aczini idrak edip kudreti sonsuz olan Rabbine sığınmasıdır.”",
            "en": "“Supplication is recognizing one's weakness and taking refuge in the Lord of infinite power.”",
        },
        "source": {"tr": "Ebû Osman el-Hîrî (Tasavvuf Geleneği)", "en": "Abu 'Uthman al-Hiri (Sufi Tradition)"},
        "note": {"tr": "Duanın özündeki kulluk bilincini açıklar.", "en": "Explains the awareness of servanthood at the core of supplication."},
    },
    {
        "topic": {"tr": "Regaip Gecesinde Arzu ve Yöneliş", "en": "Aspiration and Turning Toward Allah on Regaib Night"},
        "text": {
            "tr": "“Regaip gecesi, hayırlı arzuların ve kalbî yönelişlerin Rabbimizin rahmetine arz edildiği müstesna bir gecedir.”",
            "en": "“Regaib Night is a distinct night when wholesome aspirations and heartfelt devotion are turned toward Allah's mercy.”",
        },
        "source": {"tr": "İslam Âlimleri ve Arifler (Tasavvuf Geleneği)", "en": "Islamic Scholars and 'Arifs (Sufi Tradition)"},
        "note": {"tr": "Regaip gecesinin hayırlı istek ve yöneliş anlamını ifade eder.", "en": "Expresses the meaning of wholesome aspiration and devotion on Regaib Night."},
    },
    {
        "topic": {"tr": "Ramazan'a Manevi Hazırlık Bütünlüğü", "en": "Holistic Spiritual Preparation for Ramadan"},
        "text": {
            "tr": "“Recep ve Şaban'da ekilen güzel hasletler, Ramazan geldiğinde olgun meyveye dönüşür.”",
            "en": "“Virtuous traits cultivated in Rajab and Sha'ban ripen into fruit when Ramadan arrives.”",
        },
        "source": {"tr": "İslam Âlimleri ve Arifler (Tasavvuf Geleneği)", "en": "Islamic Scholars and 'Arifs (Sufi Tradition)"},
        "note": {"tr": "Üç ayın birbirini tamamlayan manevi bütünlüğünü gösterir.", "en": "Shows the complementary spiritual unity of the Three Months."},
    },
    {
        "topic": {"tr": "Büyüklerin Nasihatini Amel Etmek", "en": "Putting the Counsel of Elders into Practice"},
        "text": {
            "tr": "“Sözün güzelliği, kalbe yerleşip güzel bir amele ve ahlaka dönüşmesiyle tamamlanır.”",
            "en": "“The beauty of counsel is fulfilled when it settles in the heart and turns into good deeds and character.”",
        },
        "source": {"tr": "İslam Âlimleri ve Arifler (Tasavvuf Geleneği)", "en": "Islamic Scholars and 'Arifs (Sufi Tradition)"},
        "note": {"tr": "Hikmetli sözlerin hayata geçirilmesinin önemini vurgular.", "en": "Emphasizes putting wise counsel into daily practice."},
    },
    {
        "topic": {"tr": "Mübarek Vakitlerde Kardeşlik ve Dua", "en": "Brotherhood and Supplication in Blessed Times"},
        "text": {
            "tr": "“Mübarek gecelerde edilen duaya kardeşleri de dahil etmek, duanın bereketini artırır.”",
            "en": "“Including one's brothers and sisters in supplications made on sacred nights increases the blessing of prayer.”",
        },
        "source": {"tr": "İslam Âlimleri ve Arifler (Tasavvuf Geleneği)", "en": "Islamic Scholars and 'Arifs (Sufi Tradition)"},
        "note": {"tr": "Mübarek vakitlerde toplumsal dayanışma ve kardeşlik duasını hatırlatır.", "en": "Reminds of solidarity and praying for others during blessed times."},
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
            "tr": "Bediüzzaman Said Nursi — Risale-i Nur Külliyatı",
            "en": "Bediüzzaman Said Nursi — Risale-i Nur Collection",
        },
        "note": {
            "tr": "Mübarek vakit ve gecelerde amellerin manevi karşılığının katlanarak artmasını ifade eder.",
            "en": "Expresses the multiplied spiritual reward of deeds in sacred times and nights.",
        },
    },
    {
        "topic": {"tr": "Ramazan-ı Şerif ve Uzun Bir Hayat-ı Bâkiye Kazandırması", "en": "Blessed Ramadan and Gaining an Enduring Eternal Life"},
        "text": {
            "tr": (
                "“Evet Ramazan-ı Şerif; bu fâni dünyada, fâni ömür içinde ve kısa bir hayatta bâki bir ömür ve uzun "
                "bir hayat-ı bâkiyeyi tazammun eder, kazandırır. Evet bir tek Ramazan, seksen sene bir ömür semeratını "
                "kazandırabilir.”"
            ),
            "en": (
                "“Yes, Blessed Ramadan encompasses and grants an enduring life and a long eternal life within this "
                "ephemeral world, fleeting lifespan, and short life. Indeed, a single Ramadan can yield the fruits of an "
                "eighty-year lifespan.”"
            ),
        },
        "source": {
            "tr": "Bediüzzaman Said Nursi — Risale-i Nur Külliyatı, Mektubat (Yirmi Dokuzuncu Mektup)",
            "en": "Bediüzzaman Said Nursi — Risale-i Nur Collection, Maktubat (Twenty-Ninth Letter)",
        },
        "note": {
            "tr": "Ramazan-ı Şerif'in fâni ömür içinde bâki bir manevi kazanç vesilesi olduğunu izah eder.",
            "en": "Explains how Blessed Ramadan serves as a means to enduring spiritual gain within a fleeting lifespan.",
        },
    },
    {
        "topic": {"tr": "Şuhûr-u Selâse ve Meşhur Gecelerde Yapılan Dualar", "en": "Supplications Made in the Three Months and Blessed Nights"},
        "text": {
            "tr": (
                "“Şuhûr-u Selâse'de, hususan leyali-i meşhurede, hem Ramazan'da, hususan Leyle-i Kadir'de duâ etmek, "
                "kabule karin olması rahmet-i İlâhiyeden kaviyyen...”"
            ),
            "en": (
                "“Making supplication during the Three Months, especially on the blessed nights, and also in Ramadan, "
                "especially on Laylat al-Qadr, is strongly expected to be met with acceptance by Divine mercy...”"
            ),
        },
        "source": {
            "tr": "Bediüzzaman Said Nursi — Risale-i Nur Külliyatı",
            "en": "Bediüzzaman Said Nursi — Risale-i Nur Collection",
        },
        "note": {
            "tr": "Üç aylar ve meşhur gecelerde dua ve ilticanın önemine işaret eder.",
            "en": "Points to the importance of supplication and turning to Allah during the Three Months and blessed nights.",
        },
    },
]
def build_unique_records(
    seeds: list[dict],
    category: str,
    badge_tr: str,
    badge_en: str,
) -> list[dict]:
    unique_items: list[dict] = []
    seen_texts: set[str] = set()
    for seed in seeds:
        key_tr = seed["text"]["tr"].strip()
        if key_tr in seen_texts:
            continue
        seen_texts.add(key_tr)
        unique_items.append(
            {
                "category": category,
                "badge": {"tr": badge_tr, "en": badge_en},
                "topic": seed["topic"],
                "text": seed["text"],
                "source": seed["source"],
                "note": seed["note"],
            }
        )
    return unique_items


verses_list = build_unique_records(BASE_VERSES, "verses", "Ayet ve Meal", "Verse & Translation")
hadiths_list = build_unique_records(BASE_HADITHS, "hadiths", "Hadis", "Hadith")
awliya_list = build_unique_records(BASE_AWLIYA, "awliya", "Veli Kullar", "Awliya Sayings")
bediuzzaman_list = build_unique_records(BASE_BEDIUZZAMAN, "bediuzzaman", "Bediüzzaman Hazretleri", "Bediüzzaman Said Nursi")

RECORDS = verses_list + hadiths_list + awliya_list + bediuzzaman_list

apply_anti_copy_protection()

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
        "all": f"{ui['tab_all']} ({len(RECORDS)})",
        "verses": f"{ui['tab_verses']} ({len(verses_list)})",
        "hadiths": f"{ui['tab_hadiths']} ({len(hadiths_list)})",
        "awliya": f"{ui['tab_awliya']} ({len(awliya_list)})",
        "bediuzzaman": f"{ui['tab_bediuzzaman']} ({len(bediuzzaman_list)})",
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