const BOOK='https://www.fresha.com/a/bodies-bali-jl-toya-ning-ii-kabupaten-de-badung-jalan-toya-ning-ii-ishqbvao/all-offer?menu=true&share=true&pId=2752311';
const WA='https://wa.me/628135973253';
let lang=document.body.dataset.pageLang||'en';
const languageCodes = ['en', 'fr', 'id', 'ru'];
const localeIndex = () => languageCodes.indexOf(lang);
const say = (en, fr, id, ru) => [en, fr, id, ru][localeIndex()];
const fr = {
  "navTreat": "Nos soins",
  "navPackages": "Nos forfaits",
  "navVisit": "Nous trouver",
  "book": "Réserver",
  "hero": "Votre corps, notre expertise",
  "heroText": "BODIES est un studio spécialisé dans le drainage lymphatique et la madérothérapie à Uluwatu. Chaque séance s’adapte à vos besoins et à la pression qui vous convient.",
  "explore": "Nos soins",
  "intro": "Un endroit rien que pour vous",
  "introText": "Prenez un moment pour ralentir, vous détendre et profiter d’un moment rien que pour vous.",
  "p1": "Des mains expertes",
  "p1Text": "Nos thérapeutes sont formées au drainage lymphatique et à la madérothérapie. Elles adaptent leurs gestes à ce dont votre corps a besoin.",
  "p2": "Des petites attentions",
  "p2Text": "Une boisson à votre arrivée, un bain de pieds avant le soin, puis une boisson rafraîchissante pour prolonger ce moment.",
  "p3": "À votre rythme",
  "p3Text": "Notre équipe vous accueille dans un cadre chaleureux et prend le temps de vous écouter. Votre confort est notre priorité.",
  "treatTitle": "Nos soins",
  "lymph": "Drainage lymphatique",
  "sculpt": "Soins sculptants",
  "addonTitle": "Prolongez votre séance",
  "chooseTitle": "Quel soin est fait pour vous ?",
  "c1": "Je ressens une sensation de gonflement",
  "c2": "Je cherche un soin sculptant",
  "c3": "Je recherche un drainage lymphatique relaxant",
  "talk": "Vous hésitez ? Notre équipe peut vous aider à choisir.",
  "faqTitle": "Avant votre visite",
  "visitTitle": "BODIES - Madero &amp; Massage",
  "directions": "Itinéraire sur Google Maps",
  "hours": "Lun.–sam. : 10 h–20 h<br>Dim. : fermé",
  "bookHeader": "Réserver",
  "skip": "Aller au contenu",
  "navStudio": "Notre studio",
  "c4": "Je souhaite cibler les fessiers",
  "studioTitle": "Un accueil tout en douceur",
  "studioText": "À votre arrivée, nous vous offrons une boisson et un bain de pieds. Avant votre soin, nous recueillons vos attentes, les zones que vous souhaitez privilégier ainsi que la pression désirée.",
  "planVisit": "Préparer votre visite",
  "reviewLink": "Avis sur Fresha",
  "appleDirections": "Itinéraire dans Plans (Apple)",
  "packageTitle": "Nos forfaits",
  "navReviews": "Avis",
  "reviewsTitle": "Nos clients en parlent le mieux",
  "reviewsCount": "Google · <strong>5,0 / 5</strong> · 300+ avis",
  "freshaCount": "Fresha · <strong>5,0 / 5</strong> · 100+ notes",
  "reviewLetizia": "<q>si attentionnée, compétente et sincèrement bienveillante</q>",
  "reviewNext": "Avis suivants",
  "reviewPause": "Pause",
  "reviewPlay": "Reprendre",
  "reviewMuhammed": "<q>Elle était très professionnelle et la pression du massage était parfaite.</q>",
  "reviewLucy": "<q>Un moment très relaxant dans un cadre magnifique et paisible.</q>",
  "reviewYuliya": "<q>Un très bel endroit pour les massages lymphatiques.</q>",
  "reviewMadero": "Madero Therapy · Google",
  "reviewHarmony": "Lymphatic Harmony · Google",
  "reviewLymph": "Massage lymphatique · Google",
  "reviewsNote": "Extraits d’avis publiés sur Google et Fresha, traduits en français.",
  "allGoogleReviews": "Avis sur Google",
  "faceNote": "Nos soins ciblent le corps. Le soin du visage est disponible parmi nos <a class=\"text-link\" href=\"#treatment-add-ons\">soins complémentaires</a>.",
  "addonCombine": "Nos soins complémentaires de 20 minutes sont disponibles uniquement en complément d’un soin du corps. Vous pouvez en ajouter un ou plusieurs à votre séance. Ils ne peuvent pas être réservés séparément.",
  "navFaq": "FAQ",
  "contact": "Contact"
};

const indonesian = {
  "skip": "Lewati ke konten",
  "navTreat": "Perawatan",
  "navPackages": "Paket",
  "navStudio": "Studio",
  "navReviews": "Ulasan",
  "navFaq": "FAQ",
  "navVisit": "Lokasi",
  "book": "Reservasi sekarang",
  "bookHeader": "Reservasi",
  "hero": "Tubuh Anda, keahlian kami",
  "heroText": "Studio perawatan tubuh di Uluwatu yang mengkhususkan diri dalam drainase limfatik dan maderoterapi, dengan pendekatan yang disesuaikan dengan kebutuhan Anda.",
  "explore": "Lihat perawatan",
  "intro": "Tempat khusus untuk Anda",
  "introText": "Tempat untuk sejenak melambat, merasa nyaman, dan menikmati waktu untuk diri sendiri.",
  "p1": "Keahlian dalam setiap sentuhan",
  "p1Text": "Terapis kami terlatih dalam drainase limfatik dan maderoterapi. Mereka memadukan pengetahuan, keterampilan, dan perhatian pada kebutuhan tubuh Anda.",
  "p2": "Perhatian pada setiap detail",
  "p2Text": "Minuman selamat datang, ritual membasuh kaki, dan minuman segar setelah perawatan. Perhatian kecil yang membuat kunjungan Anda lebih menyenangkan.",
  "p3": "Tempat untuk merasa nyaman",
  "p3Text": "Suasana hangat dan tenang, dengan kenyamanan Anda sebagai prioritas. Kami menyediakan waktu untuk merawat Anda dengan sepenuh perhatian.",
  "treatTitle": "Jelajahi perawatan kami",
  "lymph": "Limfatik",
  "sculpt": "Pembentukan tubuh",
  "faceNote": "Perawatan tubuh berfokus pada area tubuh. Untuk wajah, Anda dapat memilih <a class=\"text-link\" href=\"#treatment-add-ons\">perawatan tambahan</a>.",
  "addonTitle": "Sedikit waktu tambahan",
  "addonCombine": "Perawatan tambahan hanya tersedia bersama perawatan tubuh. Anda dapat menggabungkan beberapa pilihan dalam satu sesi.",
  "packageTitle": "Jelajahi paket kami",
  "chooseTitle": "Apa yang Anda cari?",
  "c1": "Kaki terasa berat",
  "c2": "Perawatan pembentukan tubuh",
  "c3": "Pijat lembut dan menenangkan",
  "c4": "Perawatan khusus area bokong",
  "talk": "Butuh bantuan memilih? Hubungi tim kami.",
  "studioTitle": "Luangkan waktu sebelum sesi Anda",
  "studioText": "Kami menyambut Anda dengan minuman dan ritual membasuh kaki. Sebelum sesi dimulai, kami akan menanyakan kebutuhan Anda dan tekanan pijat yang Anda sukai.",
  "planVisit": "Rencanakan kunjungan",
  "reviewsTitle": "Kata pelanggan kami",
  "reviewsCount": "Google · <strong>5,0 / 5</strong> · 300+ ulasan",
  "allGoogleReviews": "Ulasan di Google",
  "freshaCount": "Fresha · <strong>5,0 / 5</strong> · 100+ penilaian",
  "reviewLink": "Ulasan di Fresha",
  "reviewLetizia": "<q>Sangat perhatian, terampil, dan tulus dalam merawat.</q>",
  "reviewMuhammed": "<q>Terapisnya hebat dan sangat profesional. Tekanan pijatnya juga pas.</q>",
  "reviewLucy": "<q>Sangat menenangkan, dengan suasana yang indah dan damai.</q>",
  "reviewYuliya": "<q>Tempat yang sangat nyaman untuk pijat limfatik.</q>",
  "reviewMadero": "Madero Therapy · Google",
  "reviewHarmony": "Lymphatic Harmony · Google",
  "reviewLymph": "Pijat limfatik · Google",
  "reviewNext": "Ulasan berikutnya",
  "reviewPause": "Jeda",
  "reviewPlay": "Lanjutkan",
  "reviewsNote": "Kutipan terpilih dari ulasan Google dan Fresha, diterjemahkan ke Bahasa Indonesia.",
  "faqTitle": "Yang perlu Anda tahu<br>sebelum berkunjung",
  "visitTitle": "BODIES - Madero &amp; Massage",
  "hours": "Sen–Sab, 10.00–20.00<br>Min, tutup",
  "directions": "Petunjuk arah di Google Maps",
  "appleDirections": "Petunjuk arah di Apple Maps",
  "contact": "Kontak"
};

const russian = {"navTreat": "Наши процедуры",
  "navPackages": "Пакеты", "navVisit": "Как нас найти", "book": "Записаться", "hero": "Ваше тело — наша забота и опыт", "heroText": "BODIES — студия в Улувату, специализирующаяся на лимфодренажном массаже и мадеротерапии. Мы подбираем технику и силу нажатия с учётом ваших пожеланий.", "explore": "Наши процедуры", "intro": "Место только для вас", "introText": "Позвольте себе замедлиться, расслабиться и посвятить немного времени себе.", "p1": "В руках профессионалов", "p1Text": "Наши специалисты обучены лимфодренажному массажу и мадеротерапии. Они подбирают технику с учётом потребностей вашего тела.", "p2": "Приятные мелочи", "p2Text": "Приветственный напиток, ванночка для ног перед процедурой и освежающий напиток после неё, чтобы продлить приятный момент.", "p3": "В вашем ритме", "p3Text": "Мы встречаем вас в уютной обстановке и внимательно выслушиваем ваши пожелания. Ваш комфорт для нас на первом месте.", "treatTitle": "Наши процедуры", "lymph": "Лимфодренажный массаж", "sculpt": "Моделирующие процедуры", "addonTitle": "Продлите сеанс", "chooseTitle": "Какая процедура вам подойдёт?", "c1": "Меня беспокоит отёчность", "c2": "Я ищу моделирующую процедуру", "c3": "Я ищу расслабляющий лимфодренажный массаж", "c4": "Я хочу уделить особое внимание ягодицам", "talk": "Сомневаетесь? Мы поможем вам выбрать процедуру.", "faqTitle": "Перед визитом", "visitTitle": "BODIES - Madero &amp; Massage", "directions": "Маршрут в Google Картах", "hours": "Пн–сб: 10:00–20:00<br>Вс: закрыто", "bookHeader": "Записаться", "skip": "Перейти к содержанию", "navStudio": "Наша студия", "studioTitle": "Тёплый приём", "studioText": "По прибытии мы предложим вам напиток и ванночку для ног. Перед процедурой мы обсудим ваши пожелания, зоны, которым стоит уделить особое внимание, и комфортную для вас силу нажатия.", "planVisit": "Подготовиться к визиту", "reviewLink": "Отзывы на Fresha", "appleDirections": "Маршрут в Картах Apple", "packageTitle": "Пакеты процедур", "navReviews": "Отзывы", "reviewsTitle": "Лучше всего о нас расскажут наши клиенты", "reviewsCount": "Google · <strong>5,0 / 5</strong> · 300+ отзывов", "freshaCount": "Fresha · <strong>5,0 / 5</strong> · 100+ оценок", "reviewLetizia": "<q>такая внимательная, умелая и искренне заботливая</q>", "reviewNext": "Следующий отзыв", "reviewPause": "Пауза", "reviewPlay": "Продолжить", "reviewMuhammed": "<q>Она была очень профессиональна, а сила нажатия во время массажа — идеальной.</q>", "reviewLucy": "<q>Очень расслабляющий сеанс в красивом и спокойном месте.</q>", "reviewYuliya": "<q>Прекрасное место для лимфодренажного массажа.</q>", "reviewMadero": "Madero Therapy · Google", "reviewHarmony": "Lymphatic Harmony · Google", "reviewLymph": "Лимфодренажный массаж · Google", "reviewsNote": "Фрагменты отзывов из Google и Fresha в переводе на русский язык.", "allGoogleReviews": "Отзывы в Google", "faceNote": "Наши основные процедуры предназначены для тела. Уход за лицом доступен в качестве <a class=\"text-link\" href=\"#treatment-add-ons\">дополнительной процедуры</a>.", "addonCombine": "Дополнительные процедуры длятся 20 минут и доступны только вместе с процедурой для тела. К сеансу можно добавить одну или несколько таких процедур. Отдельная запись на них недоступна.", "navFaq": "Вопросы и ответы", "contact": "Контакты"};

const descriptions={
  welcomeStudioAlt: ['Reception and seating area at BODIES', 'La réception et le coin salon de BODIES', 'Area resepsionis dan ruang tunggu BODIES', "Стойка регистрации и зона отдыха в BODIES"],
  welcomeGuestsAlt: ['Two guests dressed in white in the studio lounge', 'Deux clientes vêtues de blanc dans le salon du studio', 'Dua tamu berpakaian putih di ruang tunggu studio', "Две гостьи в белом в зоне отдыха студии"],
  welcomeFootBathAlt: ['Flower petals and towels prepared for the foot bath', 'Des pétales de fleurs et des serviettes préparés pour le bain de pieds', 'Kelopak bunga dan handuk yang disiapkan untuk rendam kaki', "Лепестки цветов и полотенца для ванночки для ног"],
  welcomeDrinkAlt: ['Two drinks served on wooden trays', 'Deux boissons servies sur des plateaux en bois', 'Dua minuman disajikan di atas nampan kayu', "Два напитка на деревянных подносах"],
  welcomeDeskAlt: ['A team member greeting a guest at the reception desk', 'Une membre de l’équipe accueille une cliente à la réception', 'Seorang staf menyambut tamu di meja resepsionis', "Сотрудница встречает гостью у стойки регистрации"],
  heroAlt:['Body massage at BODIES','Massage du corps chez BODIES', 'Pijat tubuh di BODIES', "Массаж тела в BODIES"],
  receptionAlt:['The softly lit reception and seating area at BODIES','La réception et le coin salon de BODIES, éclairés d’une lumière douce', "Area penerimaan dan ruang tunggu BODIES dengan pencahayaan lembut", "Стойка регистрации и зона отдыха BODIES с мягким освещением"],
  detailAlt:['The BODIES treatment room with arched mirrors and three massage beds','La salle de soins BODIES avec miroirs arrondis et trois tables de massage', "Ruang perawatan BODIES dengan cermin lengkung dan tiga tempat tidur pijat", "Кабинет BODIES с арочными зеркалами и тремя массажными столами"]
};
const english=Object.fromEntries([...document.querySelectorAll('[data-t]')].map(el=>[el.dataset.t,el.innerHTML]));
const treatments=[{id:'slim',category:'lymph',name:'Lymphatic Slimming',time:'60 / 90 min',text:["A dynamic and rhythmic lymphatic massage combining drainage and modelling techniques to stimulate the lymphatic system, support circulation and help reduce water retention and bloating. We make our own signature oil for this treatment.","Ce massage dynamique, réalisé avec notre huile signature, allie drainage lymphatique et modelage du corps. Des mouvements rythmés et ciblés stimulent la circulation, aident à réduire les gonflements liés à la rétention d’eau et procurent une sensation de légèreté.","Pijat limfatik dengan gerakan dinamis dan berirama yang memadukan teknik drainase dan pembentukan tubuh untuk merangsang sistem limfatik, mendukung sirkulasi, serta membantu mengurangi retensi cairan dan rasa kembung. Kami meracik sendiri minyak khas untuk perawatan ini.","Динамичный массаж с нашим фирменным маслом сочетает лимфодренаж и моделирование контуров тела. Ритмичные целенаправленные движения стимулируют кровообращение, помогают уменьшить отёчность, связанную с задержкой жидкости, и дарят ощущение лёгкости."]},{id:'madero',category:'sculpt',name:'Madero Therapy',time:'60 / 90 min',text:["A dynamic sculpting massage combining our Lymphatic Slimming techniques with wooden tools to stimulate circulation, work on body contours and help improve the appearance of skin texture. We use our signature oil. Choose 60 minutes for up to two areas, or 90 minutes for the full body.","Ce massage sculptant allie les techniques du Lymphatic Slimming à l’usage d’outils en bois. Il favorise la circulation, travaille les contours du corps et aide à améliorer l’aspect de la peau. Optez pour une séance de 60 minutes pour cibler une à deux zones, ou de 90 minutes pour un soin du corps entier.","Pijat pembentukan tubuh yang dinamis, memadukan teknik Lymphatic Slimming dengan alat kayu untuk merangsang sirkulasi, membentuk kontur tubuh, dan membantu memperbaiki tampilan tekstur kulit. Kami menggunakan minyak khas BODIES. Pilih 60 menit untuk maksimal dua area atau 90 menit untuk seluruh tubuh.","Этот моделирующий массаж сочетает технику Lymphatic Slimming с использованием деревянных инструментов. Он стимулирует кровообращение, помогает подчеркнуть контуры тела и улучшить внешний вид кожи. Выберите 60 минут для одной или двух зон либо 90 минут для массажа всего тела."]},{id:'harmony',category:'lymph',name:'Lymphatic Harmony',time:'60 / 90 min',text:["A gentle and relaxing manual lymphatic drainage (MLD) treatment performed with powder. Soft, slow techniques stimulate lymph flow, support natural drainage and help reduce water retention and bloating. The treatment is performed face up throughout.","Ce drainage lymphatique manuel se distingue par ses mouvements doux, lents et précis. Pratiqué sans huile, il favorise la circulation lymphatique, aide à atténuer la rétention d’eau et les sensations de gonflement, tout en procurant une profonde relaxation.","Drainase limfatik manual (MLD) yang lembut dan menenangkan, menggunakan bedak. Gerakan ringan dan perlahan merangsang aliran limfa, mendukung drainase alami, serta membantu mengurangi retensi cairan dan rasa kembung. Anda berbaring telentang sepanjang sesi.","Мягкие, медленные и точные движения отличают этот ручной лимфодренажный массаж. Процедура проводится без масла, способствует движению лимфы, помогает уменьшить задержку жидкости и ощущение отёчности и глубоко расслабляет."]},{id:'glute',category:'sculpt',name:'Glute Sculpt',time:'45 min',text:["A focused sculpting treatment for the glutes, combining wooden tools with deep, rhythmic manual techniques to stimulate circulation, support skin tone and enhance natural curves. We use our signature oil.","Un massage sculptant ciblé sur les fessiers, alliant les techniques du Lymphatic Slimming à l’usage d’outils en bois pour favoriser la circulation, améliorer l’aspect de la peau et souligner les courbes naturelles.","Perawatan pembentukan tubuh yang berfokus pada area bokong. Alat kayu dipadukan dengan pijatan manual yang dalam dan berirama untuk merangsang sirkulasi, membantu menjaga kekencangan kulit, dan menonjolkan lekuk alami. Kami menggunakan minyak khas BODIES.","Моделирующий массаж ягодиц сочетает технику Lymphatic Slimming с использованием деревянных инструментов, чтобы стимулировать кровообращение, улучшить внешний вид кожи и подчеркнуть естественные формы."]}];
treatments[0].rates=[[60,330000],[90,470000]];
treatments[1].rates=[[60,470000],[90,600000]];
treatments[2].rates=[[60,390000],[90,530000]];
treatments[3].rates=[[45,350000]];
const faqs = [
  [
    "Should I book 60 or 90 minutes?",
    "Quelle est la différence entre 60 et 90 min ?",
    "<p>For <strong>Madero Therapy</strong>, 60 minutes covers up to two areas; 90 minutes covers the full body. For <strong>Lymphatic Slimming</strong> and <strong>Lymphatic Harmony</strong>, 60 minutes can cover the body without a specific focus. If you want a full-body session with extra time on a particular area, choose 90 minutes. The face isn’t included in body treatments.</p>",
    "<p>Pour la <strong>Madero Therapy</strong>, comptez 60 minutes pour une ou deux zones, et 90 minutes pour le corps entier. Pour le <strong>Lymphatic Slimming</strong> et le <strong>Lymphatic Harmony</strong>, 60 minutes permettent de travailler l’ensemble du corps, sans insister sur une zone. Avec 90 minutes, nous pouvons consacrer plus de temps aux zones de votre choix. Les soins du visage sont proposés en complément.</p>"
  ],
  [
    "Does it hurt or leave bruises?",
    "Le soin est-il douloureux ? Peut-il laisser des bleus ?",
    "<p>Lymphatic Harmony uses gentle pressure. Lymphatic Slimming and Madero Therapy use firm pressure and typically leave no marks. Bruising can happen if you have sensitive skin or bruise easily. Please tell your therapist if you feel any discomfort during the session so she can adjust the pressure.</p>",
    "<p>La pression est douce pendant <strong>Lymphatic Harmony</strong>, et plus ferme pendant <strong>Lymphatic Slimming</strong> et <strong>Madero Therapy</strong>. Ces soins ne laissent généralement pas de marques, mais des bleus peuvent apparaître si votre peau est sensible ou si vous marquez facilement. Si un geste vous gêne, dites-le à votre thérapeute pendant le soin pour qu’elle adapte la pression.</p>"
  ],
  [
    "How should I prepare for my visit?",
    "Comment me préparer avant mon soin ?",
    "<p><strong>Stay hydrated.</strong> Drink enough water before your session and avoid alcohol.</p><p><strong>Eat light.</strong> Avoid heavy meals before your session.</p><p><strong>Share your concerns.</strong> Let us know about any medical conditions or specific concerns before your treatment.</p><p><strong>Arrive 10 minutes early.</strong> Enjoy your welcome drink and take a moment to relax before your treatment.</p>",
    "<p><strong>Hydratez-vous.</strong> Buvez de l’eau avant votre séance et évitez l’alcool.</p><p><strong>Mangez léger.</strong> Évitez de prendre un repas copieux juste avant le soin.</p><p><strong>Signalez-nous vos besoins.</strong> Informez-nous de tout problème de santé ou besoin particulier avant la séance.</p><p><strong>Arrivez 10 minutes à l’avance.</strong> Vous aurez le temps de savourer votre boisson de bienvenue et de vous détendre.</p>"
  ],
  [
    "Can men book these treatments?",
    "Les hommes peuvent-ils réserver un soin ?",
    "<p>Yes. Our body treatments are available to men and women. We adapt the focus and pressure to each guest.</p>",
    "<p>Oui, nos soins s’adressent à tout le monde. Nous adaptons la pression et les zones travaillées à vos besoins.</p>"
  ],
  [
    "Do you offer home visits?",
    "Proposez-vous des soins à domicile ?",
    "<p>All treatments take place at our studio in Ungasan.</p>",
    "<p>Tous les soins ont lieu dans notre studio d’Ungasan.</p>"
  ],
  [
    "How do I book or change an appointment?",
    "Comment réserver ou modifier un rendez-vous ?",
    "<p>Book online through Fresha or contact us on WhatsApp. Cancellations and rescheduling requests must be made at least 12 hours before your appointment starts.</p>",
    "<p>Réservez en ligne via Fresha ou contactez-nous sur WhatsApp. Les annulations et les demandes de modification doivent nous parvenir au moins 12 heures avant le début du rendez-vous.</p>"
  ],
  [
    "Do you offer treatment packages?",
    "Proposez-vous des forfaits ?",
    "<p>Yes. We offer packages of <strong>3, 5 or 10 sessions</strong>. See <a class=\"text-link\" href=\"#packages\">our packages</a> for prices by treatment and duration.</p>",
    "<p>Oui. Nous proposons des forfaits de <strong>3, 5 ou 10 séances</strong>. <a class=\"text-link\" href=\"#packages\">Consultez nos forfaits</a> pour connaître les tarifs selon le soin et la durée.</p>"
  ]
];
const russianFaqs = [["Чем отличаются Slimming и Harmony?", "<p>Обе процедуры направлены на стимуляцию лимфообращения и уменьшение ощущений отёчности и тяжести. Главное различие — в технике.</p><p><strong>Lymphatic Harmony</strong> выполняется с пудрой, мягкими, медленными и точными движениями. Это деликатная расслабляющая процедура.</p><p><strong>Lymphatic Slimming</strong> выполняется с маслом, более динамичными, ритмичными и моделирующими движениями. Такая техника сочетает более активный лимфодренаж с работой над контурами тела.</p>"], ["В чём разница между сеансами на 60 и 90 минут?", "<p>Для <strong>Madero Therapy</strong> 60 минут хватает на одну или две зоны, а 90 минут — на всё тело. В <strong>Lymphatic Slimming</strong> и <strong>Lymphatic Harmony</strong> за 60 минут можно проработать всё тело без акцента на отдельных зонах. На сеансе в 90 минут мы можем уделить больше времени выбранным вами зонам. Уход за лицом доступен как дополнительная процедура.</p>"], ["Как часто можно посещать процедуры?", "<p>Частота сеансов зависит от ваших целей, чувствительности и выбранной процедуры.</p><p><strong>Лимфодренажный массаж.</strong> Можно начать с одного или двух сеансов в неделю, а затем увеличить интервалы в зависимости от ваших потребностей.<br><strong>Мадеротерапия.</strong> Мы рекомендуем один или два сеанса в неделю. В идеале между ними стоит оставлять 48–72 часа, чтобы ткани успели восстановиться.</p><p>Для поддержания результата интервалы между сеансами можно увеличить.</p><p>Наша команда поможет подобрать подходящий для вас график.</p>"], ["Бывает ли больно? Могут ли остаться синяки?", "<p>Во время <strong>Lymphatic Harmony</strong> нажатия мягкие, а во время <strong>Lymphatic Slimming</strong> и <strong>Madero Therapy</strong> — более сильные. Обычно после процедур следов не остаётся, но при чувствительной коже или склонности к синякам они могут появиться. Если вам неприятно, скажите специалисту во время сеанса, чтобы она изменила силу нажатия.</p>"], ["Как подготовиться к процедуре?", "<p><strong>Пейте воду.</strong> Перед сеансом пейте воду и избегайте алкоголя.</p><p><strong>Выбирайте лёгкую пищу.</strong> Избегайте обильной еды непосредственно перед процедурой.</p><p><strong>Расскажите о своих потребностях.</strong> Сообщите нам заранее о проблемах со здоровьем или особых пожеланиях.</p><p><strong>Приходите на 10 минут раньше.</strong> У вас будет время выпить приветственный напиток и расслабиться.</p>"], ["Могут ли мужчины записаться на процедуру?", "<p>Да, наши процедуры доступны всем. Мы подбираем силу нажатия и зоны массажа с учётом ваших потребностей.</p>"], ["Вы проводите процедуры на дому?", "<p>Все процедуры проходят в нашей студии в Унгасане.</p>"], ["Какие способы оплаты вы принимаете?", "<p>Мы принимаем наличные и переводы между местными банками без дополнительной комиссии. При оплате международной картой или онлайн взимается банковская комиссия 3 %. Карты American Express не принимаются.</p>"]];

const indonesianFaqs = [
  [
    "Sebaiknya saya memilih sesi 60 atau 90 menit?",
    "<p>Untuk <strong>Madero Therapy</strong>, sesi 60 menit mencakup maksimal dua area dan sesi 90 menit mencakup seluruh tubuh. Untuk <strong>Lymphatic Slimming</strong> dan <strong>Lymphatic Harmony</strong>, sesi 60 menit dapat mencakup seluruh tubuh tanpa fokus khusus. Pilih 90 menit jika ingin perawatan seluruh tubuh dengan waktu ekstra di area tertentu. Perawatan wajah tersedia sebagai tambahan.</p>"
  ],
  [
    "Apakah perawatan terasa sakit atau bisa menyebabkan memar?",
    "<p>Lymphatic Harmony menggunakan tekanan lembut. Lymphatic Slimming dan Madero Therapy menggunakan tekanan kuat dan umumnya tidak meninggalkan bekas. Memar dapat terjadi jika kulit Anda sensitif atau mudah memar. Jika Anda merasa kurang nyaman selama sesi, beri tahu terapis agar tekanannya bisa disesuaikan.</p>"
  ],
  [
    "Bagaimana cara mempersiapkan kunjungan?",
    "<p><strong>Minum cukup air.</strong> Minum air putih sebelum sesi dan hindari alkohol.</p><p><strong>Makan secukupnya.</strong> Hindari makan berat sebelum sesi.</p><p><strong>Sampaikan kebutuhan Anda.</strong> Beri tahu kami jika Anda memiliki kondisi kesehatan atau keluhan khusus sebelum perawatan.</p><p><strong>Datang 10 menit lebih awal.</strong> Nikmati minuman selamat datang dan luangkan waktu untuk bersantai sebelum sesi.</p>"
  ],
  [
    "Apakah pria bisa memesan perawatan ini?",
    "<p>Ya. Perawatan tubuh kami tersedia untuk pria dan wanita. Area perawatan dan tekanan pijat disesuaikan dengan kebutuhan setiap pelanggan.</p>"
  ],
  [
    "Apakah tersedia layanan ke rumah?",
    "<p>Semua perawatan dilakukan di studio kami di Ungasan.</p>"
  ],
  [
    "Bagaimana cara memesan atau mengubah jadwal?",
    "<p>Lakukan reservasi melalui Fresha atau hubungi kami lewat WhatsApp. Pembatalan atau perubahan jadwal harus diajukan paling lambat 12 jam sebelum sesi dimulai.</p>"
  ],
  [
    "Apakah tersedia paket perawatan?",
    "<p>Ya. Kami menawarkan paket <strong>3, 5, atau 10 sesi</strong>. Lihat <a class=\"text-link\" href=\"#packages\">paket kami</a> untuk mengetahui harga berdasarkan jenis dan durasi perawatan.</p>"
  ]
];

faqs.push([
  "What payment methods do you accept?",
  "Quels moyens de paiement acceptez-vous ?",
  "<p>We accept cash and local bank transfers at no extra charge. International card payments and online payments are subject to a 3% bank fee. American Express is not accepted.</p>",
  "<p>Nous acceptons les espèces et les virements bancaires locaux sans frais supplémentaires. Des frais bancaires de 3 % s’appliquent aux paiements par carte internationale et aux paiements en ligne. Les cartes American Express ne sont pas acceptées.</p>"
]);
indonesianFaqs.push([
  "Apa saja metode pembayaran yang diterima?",
  "<p>Kami menerima pembayaran tunai dan transfer bank lokal tanpa biaya tambahan. Pembayaran dengan kartu internasional dan pembayaran online dikenakan biaya bank sebesar 3%. Kartu American Express tidak diterima.</p>"
]);

const addOns = [
  ['Lymphatic Face', 150000, 'Gentle lymphatic drainage for the face, with light, slow movements.', 'Drainage lymphatique du visage pour atténuer les gonflements et décongestionner les traits.', "Drainase limfatik lembut untuk wajah dengan gerakan ringan dan perlahan.", "Лимфодренажный массаж лица помогает уменьшить отёчность и снять припухлость."],
  ['Face Madero', 230000, 'A targeted facial massage with small wooden tools, focusing on the facial contours.', 'Massage du visage associant drainage lymphatique manuel et massage à l’aide d’outils en bois pour décongestionner, tonifier et redessiner les contours du visage. Le soin se termine par l’application d’un masque à l’aloe vera pur.', "Pijat wajah terfokus dengan alat kayu kecil untuk merawat kontur wajah.", "Массаж лица сочетает ручной лимфодренаж и работу деревянными инструментами. Он помогает уменьшить отёчность, тонизировать кожу и подчеркнуть контуры лица. В завершение наносим маску из чистого алоэ вера."],
  ['Glute Sculpt', 130000, 'A targeted extension for the glutes, combining manual massage and wooden tools.', 'Massage sculptant ciblé sur les fessiers pour améliorer l’aspect de la peau et souligner les courbes naturelles.', "Perawatan tambahan untuk area bokong yang memadukan pijat manual dan alat kayu.", "Моделирующий массаж ягодиц помогает улучшить внешний вид кожи и подчеркнуть естественные формы."]
];

function wireLinks(){document.querySelectorAll('.booking').forEach(a=>{a.href=BOOK;a.target='_blank';a.rel='noopener'});document.querySelectorAll('.whatsapp').forEach(a=>{a.href=WA;a.target='_blank';a.rel='noopener'})}
function formatCardRates(rates, i) {
  const money = new Intl.NumberFormat(['en-US', 'fr-FR', 'id-ID', 'ru-RU'][i]);
  return rates.map(([minutes, price]) =>
    `<span class="rate">${minutes} ${lang === "ru" ? "мин" : "min"} · <strong>IDR ${money.format(price)}</strong></span>`).join('');
}

function treatmentPricing(treatment, rates) {
  return `<div class="treatment-pricing">
    <div class="rate-list">${rates}</div>
    <a class="text-link booking" aria-label="${say("Book ", "Réserver ", "Reservasi ", "Записаться на ")}${treatment.name}">${say("Check availability", "Voir les disponibilités", "Cek ketersediaan", "Посмотреть свободное время")}</a>
  </div>`;
}
function renderCards() {
  const i = localeIndex();
  const photos = {
    slim: 'card-lymphatic-slimming.webp',
    harmony: 'card-lymphatic-harmony.webp',
    madero: 'card-madero-therapy-roller.webp',
    glute: 'card-glute-sculpt.webp'
  };
  const track = document.querySelector('#cards');
  const cards = ['lymph', 'sculpt'].flatMap(category => treatments.filter(t => t.category === category));
  track.innerHTML = cards.map(t => {
    const rates = formatCardRates(t.rates, i);
    return renderFlipCard({
      id: `treatment-${t.id}`, category: t.category, name: t.name,
      photo: photos[t.id], description: t.text[i], rates,
      pricing: treatmentPricing(t, rates)
    });
  }).join('');
  wireFlipCards(track);
}

function renderFlipCard({id, category, name, photo, description, pricing, answer, rates}) {
  const openLabel = say(`Show details for ${name}`, `Voir les détails de ${name}`, `Lihat detail ${name}`, `Подробнее о процедуре ${name}`);
  const closeLabel = say(`Hide details for ${name}`, `Masquer les détails de ${name}`, `Sembunyikan detail ${name}`, `Скрыть описание процедуры ${name}`);
  const title = `<div class="reading-title"><h3>${name}</h3></div>`;
  return `
    <article class="treatment-row treatment-flip" id="${id}"${category ? ` data-category="${category}"` : ''}>
      <button class="treatment-flip-toggle" type="button" aria-expanded="false" aria-controls="${id}-details"
        aria-label="${openLabel}" data-open-label="${openLabel}" data-close-label="${closeLabel}"></button>
      <div class="treatment-flip-faces">
        <div class="treatment-flip-front">
          <img src="/assets/${photo}?v=original" alt="" loading="lazy" decoding="async">
          <div class="treatment-flip-summary">
            ${title}
            <div class="rate-list">${rates}</div>
            <span class="treatment-more-info">${say('More info', 'Plus d’infos', 'Info selengkapnya', 'Подробнее')}</span>
          </div>
        </div>
        <div class="treatment-flip-back" id="${id}-details" aria-hidden="true" inert>
          ${title}
          ${answer ? `<div class="guidance-answer">${answer}</div>` : `<div class="treatment-panel with-pricing">
            <div class="treatment-info">
              <p>${description}</p>
            </div>
            ${pricing}
          </div>`}
        </div>
      </div>
    </article>`;
}

function wireFlipCards(container) {
  for (const card of container.querySelectorAll('.treatment-flip')) {
    const button = card.querySelector('.treatment-flip-toggle');
    const front = card.querySelector('.treatment-flip-front');
    const back = card.querySelector('.treatment-flip-back');
    button.addEventListener('click', () => {
      const open = button.getAttribute('aria-expanded') === 'false';
      card.classList.toggle('is-flipped', open);
      button.setAttribute('aria-expanded', String(open));
      button.setAttribute('aria-label', open ? button.dataset.closeLabel : button.dataset.openLabel);
      front.toggleAttribute('inert', open);
      back.toggleAttribute('inert', !open);
      front.setAttribute('aria-hidden', String(open));
      back.setAttribute('aria-hidden', String(!open));
    });
    card.addEventListener('click', event => {
      if (!event.target.closest('a, button')) button.click();
    });
  }
}

function renderAddOns(i) {
  const picker = document.querySelector('#addon-picker');
  const photos = ['card-lymphatic-face.webp', 'card-face-madero.webp', 'card-glute-addon.webp'];
  picker.innerHTML = addOns.map(([name, price, ...texts], index) => {
    const rates = formatCardRates([[20, price]], i);
    return renderFlipCard({
      id: `addon-${index}`, name, photo: photos[index], description: texts[i], rates,
      pricing: `<div class="treatment-pricing">
        <div class="rate-list">${rates}</div>
        <a class="text-link whatsapp" href="${WA}" target="_blank" rel="noopener">${say("Ask us on WhatsApp", "Écrivez-nous sur WhatsApp", "Hubungi kami lewat WhatsApp", "Напишите нам в WhatsApp")}</a>
      </div>`
    });
  }).join('');
  wireFlipCards(picker);
}

function renderPackages(i) {
  const money = new Intl.NumberFormat(['en-US', 'fr-FR', 'id-ID', 'ru-RU'][i]);
  const sessionCounts = [3, 5, 10];
  const packagePrices = {
    slim: [[60, [890000, 1400000, 2640000]], [90, [1270000, 1990000, 3760000]]],
    harmony: [[60, [1050000, 1660000, 3120000]], [90, [1430000, 2250000, 4240000]]],
    madero: [[60, [1270000, 1990000, 3760000]], [90, [1620000, 2550000, 4800000]]],
    glute: [[45, [950000, 1490000, 2800000]]]
  };
  const cards = ['lymph', 'sculpt'].flatMap(category => treatments.filter(t => t.category === category));
  document.querySelector('#package-cards').innerHTML = cards.map(treatment => `
    <article class="treatment-row" data-category="${treatment.category}">
      <div class="reading-title"><h3>${treatment.name}</h3></div>
      <div class="treatment-panel">
        <table class="package-prices" aria-label="${treatment.name} · ${say("Package prices", "Tarifs des forfaits", "Harga paket", "Цены на пакеты")}">
          <thead><tr><th scope="col">${say("Duration", "Durée", "Durasi", "Длительность")}</th>${sessionCounts.map(count =>
            `<th scope="col">${count} ${say("sessions", "séances", "sesi", "сеансов")}</th>`).join('')}</tr></thead>
          <tbody>${packagePrices[treatment.id].map(([duration, totals]) => `
            <tr><th scope="row">${duration} ${lang === "ru" ? "мин" : "min"}</th>${totals.map(total =>
              `<td><strong>${money.format(total)}</strong></td>`).join('')}</tr>`).join('')}</tbody>
        </table>
        <p class="package-currency">${say("Total prices in IDR", "Prix totaux en IDR", "Total harga dalam IDR", "Общая стоимость в индонезийских рупиях (IDR)")}</p>
        <a class="text-link whatsapp">${say("Ask us on WhatsApp", "Écrivez-nous sur WhatsApp", "Hubungi kami lewat WhatsApp", "Напишите нам в WhatsApp")}</a>
      </div>
    </article>`).join('');
}

function renderAnswerList(id, entries) {
  const container = document.getElementById(id);
  container.innerHTML = entries.map(([name, answer]) => `
    <details name="${id}-answers">
      <summary>${name}</summary>
      <div class="guidance-answer">${answer}</div>
    </details>`).join('');
}

function renderGuidance() {
  const i = localeIndex();
  const questions = i === 2 ? indonesianFaqs : faqs.filter(q => q[i]).map(q => [q[i], q[i + 2]]);
  if (i === 1) {
    questions.unshift([
      'Quelles sont les différences entre le Slimming et le Harmony ?',
      `<p>Ces deux soins visent à stimuler la circulation lymphatique et à atténuer les sensations de gonflement et de lourdeur. Leur principale différence réside dans la technique utilisée.</p>
      <p>Le <strong>Lymphatic Harmony</strong> est réalisé avec de la poudre, à travers des mouvements doux, lents et précis. Il privilégie une approche délicate et relaxante.</p>
      <p>Le <strong>Lymphatic Slimming</strong> est réalisé avec de l’huile, à travers des mouvements plus dynamiques, rythmés et sculptants. Il offre une approche plus stimulante du drainage lymphatique, associée à un travail sur les contours du corps.</p>`
    ]);
    questions.splice(2, 0, [
      'À quelle fréquence puis-je recevoir vos soins ?',
      `<p>La fréquence des séances dépend de vos objectifs, de votre sensibilité et du soin choisi.</p>
      <p><strong>Drainage lymphatique</strong> : une à deux séances par semaine peuvent être envisagées, puis espacées selon vos besoins.<br>
      <strong>Madérothérapie</strong> : nous suggérons une à deux séances par semaine, en laissant idéalement 48 à 72 heures entre chaque séance pour permettre aux tissus de récupérer.</p>
      <p>Pour un entretien régulier, les séances peuvent être davantage espacées.</p>
      <p>Notre équipe peut vous conseiller sur la fréquence la plus adaptée à vos besoins.</p>`
    ]);
  }
  if (i === 0) {
    questions.unshift(["What’s the difference between Lymphatic Slimming and Lymphatic Harmony?", "<p>Both treatments aim to stimulate lymphatic circulation and ease feelings of swelling and heaviness. The main difference is the technique.</p><p><strong>Lymphatic Harmony</strong> is performed with powder, using soft, slow and precise movements. It is a delicate, relaxing approach.</p><p><strong>Lymphatic Slimming</strong> is performed with oil, using more dynamic, rhythmic and sculpting movements. It is a more stimulating approach to lymphatic drainage, combined with work on the body’s contours.</p>"]);
    questions.splice(2, 0, ["How often can I have your treatments?", "<p>How often you come depends on your goals, your sensitivity and the treatment you choose.</p><p><strong>Lymphatic drainage</strong>: one to two sessions a week can be considered, then spaced out according to your needs.<br><strong>Madero Therapy</strong>: we suggest one to two sessions a week, ideally leaving 48 to 72 hours between sessions so the tissues can recover.</p><p>For regular maintenance, sessions can be spaced further apart.</p><p>Our team can advise you on the frequency that suits you best.</p>"]);
  }
  renderAnswerList('questions', i === 3 ? russianFaqs : questions);

  const choices = [
    ['slim', 'c1', 'Heavy-feeling legs'],
    ['madero', 'c2', 'A sculpting treatment'],
    ['harmony', 'c3', 'A soft, relaxing massage'],
    ['glute', 'c4', 'Focused glute care']
  ];
  const recommendations = choices.map(([id, label, englishLabel]) => {
    const treatment = treatments.find(item => item.id === id);
    return [say(englishLabel, fr[label], indonesian[label], russian[label]), `
      <strong>${treatment.name}</strong>
      <p>${treatment.text[i]}</p>
      <a class="text-link whatsapp">${say("More info", "Plus d’infos", "Info selengkapnya", "Подробнее")}</a>`];
  });
  if (i === 1) {
    recommendations.splice(1, 0, [
      'Je fais de la rétention d’eau',
      `<p>Le Lymphatic Harmony et le Lymphatic Slimming favorisent tous deux la circulation lymphatique et peuvent aider à atténuer les sensations de gonflement et de lourdeur.</p>
      <p>Optez pour le Lymphatic Harmony si vous recherchez une approche douce et apaisante, ou pour le Lymphatic Slimming si vous préférez un drainage plus dynamique, associé à des manœuvres sculptantes.</p>`
    ]);
  }
  if (i === 0) recommendations.splice(1, 0, ['I retain water', "<p>Lymphatic Harmony and Lymphatic Slimming both support lymphatic circulation and can help ease feelings of swelling and heaviness.</p><p>Choose Lymphatic Harmony if you prefer a gentle, soothing approach, or Lymphatic Slimming if you prefer more dynamic drainage combined with sculpting movements.</p>"]);
  if (i === 3) recommendations.splice(1, 0, ["У меня задержка жидкости", "<p>Lymphatic Harmony и Lymphatic Slimming способствуют лимфообращению и могут помочь уменьшить ощущения отёчности и тяжести.</p><p>Выберите Lymphatic Harmony, если вам подходит мягкая и расслабляющая техника, или Lymphatic Slimming, если вы предпочитаете более динамичный лимфодренаж с моделирующими движениями.</p>"]);
  const careTopics = i === 3 ? [["Я недавно перенёс(-ла) операцию", ["После операции ручной лимфодренажный массаж может помочь в восстановлении, способствуя движению лимфы и уменьшая отёки.", "Перед началом сеансов обязательно получите разрешение хирурга. После этого свяжитесь с нами, чтобы мы могли подобрать процедуру с учётом ваших потребностей и рекомендаций врача."]], ["У меня липедема", ["Мягкие, медленные и точные движения ручного лимфодренажного массажа могут помочь уменьшить дискомфорт и ощущение тяжести при липедеме. Мы подбираем силу нажатия с учётом вашей чувствительности и бережно работаем с болезненными зонами.", "Эта процедура служит дополнением к подходящему медицинскому лечению."]]] : i === 2 ? [
    ['Setelah operasi', 'Sebelum memesan, tanyakan kepada dokter bedah apakah pijat lembut sesuai untuk pemulihan Anda dan kapan Anda dapat memulainya. Setelah mendapat persetujuan, hubungi kami untuk membahas pilihan sesi dan area yang perlu dihindari.'],
    ['Lipedema', 'Jika tenaga kesehatan Anda menyarankan pijat lembut, hubungi kami untuk membahas Lymphatic Harmony dan tekanan yang nyaman untuk Anda. Sesi ini bertujuan memberi kenyamanan sebagai pelengkap perawatan medis Anda.']
  ] : i === 1 ? [
    ['J’ai subi une opération récemment', ['Après une intervention chirurgicale, le drainage lymphatique manuel peut accompagner la récupération en favorisant la circulation lymphatique et en aidant à réduire les œdèmes.', 'L’accord de votre chirurgien est indispensable avant de commencer les séances. Une fois cet accord obtenu, contactez-nous afin d’adapter le soin à vos besoins et aux recommandations médicales.']],
    ['J’ai un lipœdème', ['Grâce à ses mouvements doux, lents et précis, ce drainage lymphatique manuel peut contribuer à atténuer les sensations d’inconfort et de lourdeur associées au lipœdème. La pression est adaptée à votre sensibilité afin de respecter les zones douloureuses.', 'Ce soin s’inscrit en complément d’une prise en charge médicale adaptée.']]
  ] : [
    ['After surgery', 'Before booking, ask your surgeon whether gentle massage is appropriate for your recovery and when to start. Once cleared, contact us to discuss a gentle session and any areas to avoid.'],
    ['Lipedema', 'If your healthcare professional recommends gentle massage, contact us to discuss Lymphatic Harmony and the pressure that feels right for you. This session is for comfort alongside your medical care.']
  ];
  for (const [title, description] of careTopics) {
    recommendations.push([title, `
      ${[].concat(description).map(paragraph => `<p>${paragraph}</p>`).join('')}
      <a class="text-link whatsapp">${say("Talk to our team", "Parler à notre équipe", "Hubungi tim kami", "Связаться с нами")}</a>`]);
  }
  renderAnswerList('recommendation', recommendations);
}

const quickLinks = document.querySelector('#quick-links');
const quickTrigger = quickLinks.querySelector('.quick-trigger[href="#visit"]');
const mobileContact = quickLinks.querySelector('.quick-trigger-mobile');
const mobileContactClose = quickLinks.querySelector('.quick-trigger-close');
const contactOptions = quickLinks.querySelector('#contact-options');

function setContactMenu(open) {
  quickLinks.classList.toggle('menu-open', open);
  quickTrigger.setAttribute('aria-expanded', String(open));
}

quickTrigger.setAttribute('role', 'button');
quickTrigger.setAttribute('aria-controls', 'contact-options');
quickTrigger.setAttribute('aria-expanded', 'false');
quickTrigger.addEventListener('click', event => {
  setContactMenu(!quickLinks.classList.contains('menu-open'));
  event.preventDefault();
});
quickTrigger.addEventListener('keydown', event => {
  if (event.key !== ' ') return;
  event.preventDefault();
  quickTrigger.click();
});
const visitSection = document.querySelector('#visit');

function updateQuickLinksColor() {
  const visibleTrigger = [quickTrigger, mobileContact, mobileContactClose].find(trigger => trigger.getClientRects().length);
  const trigger = visibleTrigger.getBoundingClientRect();
  const visit = visitSection.getBoundingClientRect();
  const center = (trigger.top + trigger.bottom) / 2;
  quickLinks.classList.toggle('on-terracotta', center >= visit.top && center <= visit.bottom);
}

let colorFrame = 0;
function scheduleQuickLinksColor() {
  if (colorFrame) return;
  colorFrame = requestAnimationFrame(() => {
    colorFrame = 0;
    updateQuickLinksColor();
  });
}
window.addEventListener('scroll', scheduleQuickLinksColor, {passive: true});
window.addEventListener('resize', scheduleQuickLinksColor);
window.addEventListener('hashchange', scheduleQuickLinksColor);
if ('ResizeObserver' in window) {
  new ResizeObserver(scheduleQuickLinksColor).observe(document.querySelector('main'));
}
updateQuickLinksColor();

document.addEventListener('click', event => {
  if (quickLinks.classList.contains('menu-open') && !event.composedPath().includes(quickLinks)) setContactMenu(false);
});
quickLinks.addEventListener('keydown', event => {
  if (event.key === 'Escape' && quickLinks.classList.contains('menu-open')) {
    setContactMenu(false);
    quickTrigger.focus();
  }
});
contactOptions.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  setContactMenu(false);
  quickTrigger.focus();
}));

const carouselUpdates = ['cards', 'package-cards'].map(id => {
  const track = document.getElementById(id);
  const controls = document.createElement('div');
  const previous = document.createElement('button');
  const next = document.createElement('button');
  const categoryButtons = [...track.closest('section').querySelectorAll('[data-filter]')];

  track.classList.add('carousel-track');
  track.tabIndex = 0;
  track.setAttribute('role', 'region');
  controls.className = 'carousel-controls';
  for (const button of [previous, next]) {
    button.type = 'button';
    button.setAttribute('aria-controls', id);
    controls.append(button);
  }
  track.before(controls);

  function updateButtons() {
    const maxScroll = track.scrollWidth - track.clientWidth;
    previous.disabled = track.scrollLeft <= 1;
    next.disabled = track.scrollLeft >= maxScroll - 1;
    if (!categoryButtons.length || !track.firstElementChild) return;
    const cards = [...track.children];
    const origin = cards[0].offsetLeft;
    const position = track.scrollLeft;
    const leadCard = cards.reduce((lead, card) =>
      Math.abs(card.offsetLeft - origin - position) < Math.abs(lead.offsetLeft - origin - position) ? card : lead
    );
    categoryButtons.forEach(button => {
      const active = button.dataset.filter === leadCard.dataset.category;
      button.classList.toggle('active', active);
      button.setAttribute('aria-pressed', String(active));
    });
  }

  function move(direction) {
    const card = track.querySelector('article:not([hidden])');
    if (!card) return;
    const gap = parseFloat(getComputedStyle(track).columnGap);
    track.scrollBy({
      left: direction * (card.offsetWidth + gap),
      behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
    });
  }

  categoryButtons.forEach(button => button.addEventListener('click', () => {
    const card = track.querySelector(`[data-category="${button.dataset.filter}"]`);
    track.scrollTo({
      left: card.offsetLeft - track.firstElementChild.offsetLeft,
      behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
    });
  }));
  previous.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  track.addEventListener('scroll', updateButtons, {passive: true});
  new ResizeObserver(updateButtons).observe(track);

  return () => {
    track.setAttribute('aria-label', track.closest('section').querySelector('h2').innerText);
    previous.textContent = '<';
    previous.setAttribute('aria-label', say('Previous', 'Précédent', 'Sebelumnya', "Назад"));
    next.textContent = '>';
    next.setAttribute('aria-label', say('Next', 'Suivant', 'Berikutnya', "Вперёд"));
    track.scrollTo({left: 0, behavior: 'instant'});
    updateButtons();
  };
});

const menu=document.querySelector('#menu');
function updateMenuLabel(open) {
  menu.setAttribute('aria-label', open
    ? say('Close menu', 'Fermer le menu', 'Tutup menu', "Закрыть меню")
    : say('Open menu', 'Ouvrir le menu', 'Buka menu', "Открыть меню"));
}
function closeMenu(){document.querySelector('#nav').classList.remove('open');menu.setAttribute('aria-expanded','false');updateMenuLabel(false)}
function applyLanguage(){
  document.documentElement.lang=lang;
  document.querySelector('[data-studio-step="-1"]').setAttribute('aria-label', say('Previous photo', 'Photo précédente', 'Foto sebelumnya', "Предыдущее фото"));
  document.querySelector('[data-studio-step="1"]').setAttribute('aria-label', say('Next photo', 'Photo suivante', 'Foto berikutnya', "Следующее фото"));
  document.getElementById('hero-video-toggle').setAttribute('aria-label', say('Pause background video', 'Mettre la vidéo de fond en pause', 'Jeda video latar', "Приостановить фоновое видео"));
  document.querySelectorAll('[data-t]').forEach(el=>el.innerHTML=[english, fr, indonesian, russian][localeIndex()][el.dataset.t]||english[el.dataset.t]);
  document.querySelectorAll('[data-alt]').forEach(el=>el.alt=descriptions[el.dataset.alt][localeIndex()]);
  document.querySelector('#nav').setAttribute('aria-label',say('Main navigation', 'Navigation principale', 'Navigasi utama', "Главное меню"));
  document.querySelectorAll('[data-aria="quickLinks"]').forEach(el => {
    el.setAttribute('aria-label', say('Quick links', 'Liens rapides', 'Tautan cepat', "Быстрые ссылки"));
  });
  document.querySelector('#treatments .filters').setAttribute('aria-label',say('Treatment categories', 'Catégories de soins', 'Kategori perawatan', "Категории процедур"));
  document.querySelector('#packages .filters').setAttribute('aria-label',say('Package categories', 'Catégories de forfaits', 'Kategori paket', "Категории пакетов"));
  const b=document.querySelector('#language');
  b.value = lang;
  document.querySelector('.language-code').textContent = lang.toUpperCase();
  document.querySelector('.quick-trigger-close').setAttribute('aria-label', say('Close contact menu', 'Fermer le menu de contact', 'Tutup menu kontak', "Закрыть меню контактов"));
  b.setAttribute('aria-label', say('Language', 'Langue', 'Bahasa', "Язык"));
  updateMenuLabel(menu.getAttribute('aria-expanded')==='true');
  renderCards();
  renderAddOns(localeIndex());
  renderPackages(localeIndex());
  renderGuidance();
  carouselUpdates.forEach(update => update());
  wireLinks();
}
const homePages = {en: '/', fr: '/fr/'};
document.querySelector('#language').addEventListener('change', event => {
  const next = event.currentTarget.value;
  try{localStorage.setItem('bodies-language',next)}catch{}
  if (homePages[next] && location.pathname !== homePages[next]) {
    location.href = homePages[next] + location.hash;
    return;
  }
  lang = next;
  applyLanguage();
});
menu.addEventListener('click',()=>{const open=document.querySelector('#nav').classList.toggle('open');menu.setAttribute('aria-expanded',String(open));updateMenuLabel(open)});
document.querySelectorAll('#nav a').forEach(a=>a.addEventListener('click',closeMenu));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){closeMenu();menu.focus()}});
try {
  const savedLanguage = localStorage.getItem('bodies-language');
  if (savedLanguage === 'id' || savedLanguage === 'ru') lang = savedLanguage;
} catch {}
applyLanguage();

// Native scroll observation: no animation dependency or continuous scroll work.
const motionPreference=window.matchMedia('(prefers-reduced-motion: reduce)');

const studioGallery = document.getElementById('studio-gallery');
const studioPhotos = [...studioGallery.querySelectorAll('img')];
const studioControls = studioGallery.querySelector('.studio-gallery-controls');
const studioPause = studioGallery.querySelector('[data-studio-pause]');
let studioPhotoIndex = 0;
let studioPlaying = !motionPreference.matches;
let studioInView = false;

function showStudioPhoto(step) {
  studioPhotoIndex = (studioPhotoIndex + step + studioPhotos.length) % studioPhotos.length;
  studioPhotos.forEach((photo, index) => {
    const current = index === studioPhotoIndex;
    photo.classList.toggle('is-current', current);
    photo.setAttribute('aria-hidden', String(!current));
  });
}

function setStudioPlaying(playing) {
  studioPlaying = playing;
  studioPause.querySelector('[data-t="reviewPause"]').hidden = !playing;
  studioPause.querySelector('[data-t="reviewPlay"]').hidden = playing;
}

studioControls.querySelectorAll('[data-studio-step]').forEach(button => {
  button.addEventListener('click', () => showStudioPhoto(Number(button.dataset.studioStep)));
});
studioPause.addEventListener('click', () => setStudioPlaying(!studioPlaying));
motionPreference.addEventListener('change', ({matches}) => {
  if (matches) setStudioPlaying(false);
});
studioControls.hidden = false;
setStudioPlaying(studioPlaying);
if ('IntersectionObserver' in window) {
  const studioObserver = new IntersectionObserver(([entry]) => {
    studioInView = entry.isIntersecting;
  });
  studioObserver.observe(studioGallery);
  window.setInterval(() => {
    if (studioPlaying && studioInView && !document.hidden && !studioGallery.matches(':focus-within')) showStudioPhoto(1);
  }, 6000);
}

const heroVideo = document.getElementById('hero-video');
const heroVideoToggle = document.getElementById('hero-video-toggle');
function showHeroVideo() {
  if (motionPreference.matches || navigator.connection?.saveData || heroVideo.hasAttribute('src')) return;
  heroVideo.muted = true;
  heroVideo.src = heroVideo.dataset.src;
  heroVideo.play().catch(() => {});
}
heroVideo.addEventListener('playing', () => {
  heroVideo.classList.add('is-visible');
  heroVideoToggle.hidden = false;
  heroVideoToggle.setAttribute('aria-pressed', 'false');
  heroVideoToggle.textContent = 'Ⅱ';
});
heroVideo.addEventListener('pause', () => {
  heroVideoToggle.setAttribute('aria-pressed', 'true');
  heroVideoToggle.textContent = '▶';
});
heroVideo.addEventListener('error', () => {
  heroVideo.classList.remove('is-visible');
  heroVideoToggle.hidden = true;
});
heroVideoToggle.addEventListener('click', () => {
  if (heroVideo.paused) heroVideo.play().catch(() => {});
  else heroVideo.pause();
});
motionPreference.addEventListener('change', ({matches}) => {
  if (matches) {
    heroVideo.pause();
    heroVideo.classList.remove('is-visible');
    heroVideoToggle.hidden = true;
    heroVideo.removeAttribute('src');
    heroVideo.load();
  } else showHeroVideo();
});
if (document.readyState === 'complete') showHeroVideo();
else window.addEventListener('load', showHeroVideo, {once: true});

const reviewRotation = document.querySelector('.review-rotation');
const reviewPages = [...reviewRotation.querySelectorAll('.review-grid')];
const reviewControls = reviewRotation.querySelector('.review-controls');
const nextReviews = reviewControls.querySelector('[data-review-next]');
const toggleReviews = reviewControls.querySelector('[data-review-toggle]');
const reviewPageKey = 'bodies-last-review-page';
let reviewPage = 0;
try {
  const lastPage = Number(sessionStorage.getItem(reviewPageKey) ?? -1);
  if (Number.isInteger(lastPage) && lastPage >= 0 && lastPage < reviewPages.length) {
    reviewPage = (lastPage + 1) % reviewPages.length;
  }
} catch {
  // The carousel still works if browser storage is unavailable.
}
let reviewsPlaying = !motionPreference.matches;

function showReviews(announce = false) {
  document.querySelector('#review-pages').setAttribute('aria-live', announce ? 'polite' : 'off');
  reviewPages.forEach((page, index) => {
    page.classList.toggle('inactive', index !== reviewPage);
  });
  try {
    sessionStorage.setItem(reviewPageKey, String(reviewPage));
  } catch {
    // Keep the page change even if browser storage is unavailable.
  }
}

function advanceReviews(announce = false) {
  reviewPage = (reviewPage + 1) % reviewPages.length;
  showReviews(announce);
}

function setReviewsPlaying(playing) {
  reviewsPlaying = playing;
  toggleReviews.querySelector('[data-t="reviewPause"]').hidden = !playing;
  toggleReviews.querySelector('[data-t="reviewPlay"]').hidden = playing;
}

reviewRotation.classList.add('is-ready');
reviewControls.hidden = false;
showReviews();
setReviewsPlaying(reviewsPlaying);

nextReviews.addEventListener('click', () => advanceReviews(true));
toggleReviews.addEventListener('click', () => setReviewsPlaying(!reviewsPlaying));
motionPreference.addEventListener('change', ({matches}) => setReviewsPlaying(!matches));

const reviewInterval = 8000;
let reviewsInView = false;
if ('IntersectionObserver' in window) {
  const reviewObserver = new IntersectionObserver(([entry]) => {
    reviewsInView = entry.isIntersecting;
  });
  reviewObserver.observe(reviewRotation);
}
window.setInterval(() => {
  if (reviewsPlaying && reviewsInView && !document.hidden && !reviewRotation.matches(':hover, :focus-within')) {
    advanceReviews();
  }
}, reviewInterval);

if ('IntersectionObserver' in window && !motionPreference.matches) {
  const revealGroups = document.querySelectorAll(
    '#approach > h2, #approach > p, .principles > div, ' +
    '.section-head, .filters, .carousel-controls, .carousel-track, ' +
    '.treatment-face-note, .addons > h3, .addon-combine-note, #addon-picker, ' +
    '#choose > h2, #choose > a, .guidance-list, ' +
    '.studio-copy, .studio-primary, .review-rotation, .reviews-bottom, #visit > div'
  );
  const revealObserver = new IntersectionObserver(entries => {
    for (const {target, isIntersecting} of entries) {
      if (!isIntersecting) continue;
      target.classList.add('scroll-reveal');
      revealObserver.unobserve(target);
    }
  }, {rootMargin: '0px 0px -16px 0px'});

  for (const group of revealGroups) {
    revealObserver.observe(group);
  }
}
