from fastapi import FastAPI
import random
import uvicorn

app = FastAPI()

# Delfin va Islom haqida 50 ta maxsus fakt
delfin_facts = [
    "1. Delfinlar bir ko'zi ochiq holda uxlashadi, xuddi Islom darsda uxlamayotgandek.",
    "2. Islomning aytishicha, delfinlar dengizning eng aqlli 'itlari' hisoblanadi.",
    "3. Delfinlarning har birining o'z ismi bor, Islom buni ularning hushtagidan bilib oladi.",
    "4. Islom delfinlar bilan gaplashish uchun maxsus gidrolokator sotib olmoqchi.",
    "5. Delfinlar suv ostida 15 daqiqagacha nafas olmasdan tura oladi, Islom esa 1 daqiqa.",
    "6. Islom delfinlar bilan birga suzishni 'Okean terapiyasi' deb ataydi.",
    "7. Delfinlar exolokatsiya yordamida buyumlarning shaklini ko'radi, Islom esa ko'zoynakda.",
    "8. Islomning kompyuterida 'Google' o'rniga endi delfinlar rasmi turibdi.",
    "9. Delfinlar bir-biriga yordam berishni yaxshi ko'radi, xuddi Islom kod yozishda yordam bergani kabi.",
    "10. Islom delfinlarni 'Dengiz dasturchilari' deb hisoblaydi.",
    "11. Delfinlar o'zini ko'zguda taniydi, Islom esa har kuni ertalab ko'zguda delfinni ko'radi.",
    "12. Islom delfinlar uchun maxsus 'Dolphin Language' dasturlash tilini yaratmoqchi.",
    "13. Delfinlar baliq emas, ular sutemizuvchilar, Islom buni 1-sinfda o'rgangan.",
    "14. Islomning tushiga delfinlar 'Search Engine' bo'lib kiradi.",
    "15. Delfinlar soatiga 60 km tezlikda suza oladi, Islom esa velosipedda 20 km.",
    "16. Islom delfinlarga qarab 'Nega sizlarda oyoq yo'q?' deb savol beradi.",
    "17. Delfinlar xuddi Islom kabi juda ijtimoiy va do'stona mavjudotlardir.",
    "18. Islom delfinlar uchun 'Underwater WiFi' o'rnatishni rejalashtiryapti.",
    "19. Delfinlar shirinliklarni yoqtirmaydi, lekin Islom shokoladni yaxshi ko'radi.",
    "20. Islom delfinlar bilan futbol o'ynashni orzu qiladi.",
    "21. Delfinlarning miyasi insonnikidan biroz kattaroq, Islom buni tan oladi.",
    "22. Islom delfinlar haqidagi barcha hujjatli filmlarni yoddan biladi.",
    "23. Delfinlar o'pkasi bilan nafas oladi, Islom buni har safar suzganda eslatib turadi.",
    "24. Islom delfinlarga qarab 'Sizlar ham Python bilasizlarmi?' deb so'raydi.",
    "25. Delfinlar dengiz qaroqchilaridan qo'rqmaydi, chunki yonida Islom bor.",
    "26. Islomning sevimli multfilmi - endi faqat delfinlar haqida.",
    "27. Delfinlar bir kunda 15 kg gacha baliq yeyishi mumkin, Islom esa 2 ta lavash.",
    "28. Islom delfinlar uchun maxsus 'Fin-ID' tizimini ishlab chiqmoqda.",
    "29. Delfinlar suv ustiga sakrashni yaxshi ko'radi, Islom esa quvonchidan sakraydi.",
    "30. Islom delfinlarni 'Okean posbonlari' deb ataydi.",
    "31. Delfinlar dushmanlaridan guruh bo'lib himoyalanadi, Islom ularning sardori.",
    "32. Islom delfinlar bilan 'Incognito' rejimida suzmoqchi.",
    "33. Delfinlar akulalarni haydab yubora oladi, Islom esa xatolarni (bug).",
    "34. Islom delfinlar uchun maxsus suv o'tkazmaydigan klaviatura yasadi.",
    "35. Delfinlar 20 yilgacha yashaydi, Islom esa ularni abadiy eslaydi.",
    "36. Islom delfinlar tilida 'Salom' deyishni o'rganyapti.",
    "37. Delfinlar sho'r suvni yoqtiradi, Islom esa muzqaymoqni.",
    "38. Islom delfinlar bilan birga xazina qidirishga bormoqchi.",
    "39. Delfinlarning terisi juda silliq, Islomning yangi sotib olgan telefoni kabi.",
    "40. Islom delfinlarni 'Dengizdagi eng aqlli foydalanuvchilar' deb ataydi.",
    "41. Delfinlar o'z bolasini suti bilan boqadi, Islom buni biologiyadan biladi.",
    "42. Islom delfinlar uchun 'Dolphin-OS' operatsion tizimini yozmoqda.",
    "43. Delfinlar har doim jilmayib turadi, Islom kabi doim pozitiv.",
    "44. Islom delfinlarni ko'rsa, Googleni ham esidan chiqarib qo'yadi.",
    "45. Delfinlar suv tubida uzoq tura olmaydi, Islom esa dushda soatlab qolib ketadi.",
    "46. Islom delfinlar bilan selfi tushishni dunyodagi eng zo'r ish deb biladi.",
    "47. Delfinlar kema ortidan suzishni yoqtiradi, Islom esa orzular ortidan.",
    "48. Islom delfinlar haqidagi kitobni 50 marta o'qib chiqqan.",
    "49. Delfinlar uxlab ham suza oladi, Islom esa uxlab ham kod yozadi.",
    "50. Islom ushbu faktlarni delfinlar bilan birga tasdiqlaydi."
]

@app.get("/")
async def get_dolphin_fact():
    # Tasodifiy faktni JSON formatida qaytaradi
    return {
        "mavzu": "Delfin va Islom",
        "fakt": random.choice(delfin_facts),
        "status": "Dengiz sarguzashtlari"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)