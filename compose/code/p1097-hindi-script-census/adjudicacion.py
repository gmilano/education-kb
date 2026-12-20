"""Adjudicación explícita por `slug` para el censo `p1097`.

Regla de honestidad: el DEFECTO del clasificador es RESTRICTIVO (`ESCUELA_UNICA`,
educativo pero NO reutilizable), y para los dos *tokens* que son nombre de pila indio
(`diksha`, `swayam`) el defecto es `NOMBRE_PROPIO` (contaminación). Por tanto una fila
sólo cuenta como REUTILIZABLE si está AQUÍ, nombrada a mano y con evidencia en su
descripción. Así, omitir una fila nunca infla el rendimiento de su clase.
"""
from gate import (
    NOMBRE_PROPIO, PERFIL, HOMOGRAFO, SPAM_PLANTILLA, POLITICO,
    PLATAFORMA, AGENTE, DATOS, ESCUELA_UNICA, CURSO_MATERIAL, ONG_FOLLETO,
)

ADJUDICACION = {
    # ================= CLASE B — devanagari =================
    "Hari9829/harish-meena-": ONG_FOLLETO,                      # organización estudiantil, no software
    "Braintech-admin/kripa-shankar-tiwari-school-website": ESCUELA_UNICA,
    "AkLabx/bihar-slet": CURSO_MATERIAL,                        # preparación de UNA oposición
    "Aanand112/jharkhand-yuva-jan-party": POLITICO,             # partido que usa la palabra «शिक्षा»
    "udaybeniwal/DigitalPathshala": PLATAFORMA,                 # contenido ciencias 10.º, NEP 2020
    "piyushhhxyz/SARV-SHIKSHA": PLATAFORMA,                     # Edu-Database multilingüe
    "ahiranisback4-prog/Shyamsundar-Yadav-": ONG_FOLLETO,       # descripción de un municipio nepalí
    "ganeshgowri-ASA/vidyalaya-office": HOMOGRAFO,              # suite ofimática, no educación
    "Yadu198079/mathsciencehub": PLATAFORMA,
    "Aman262626/perplexity-teacher-student-bot": AGENTE,
    "nahushpublichigh/student-and-exam-portal": PLATAFORMA,
    "nahushpublichigh/student-database-and-exam-portal": PLATAFORMA,
    "Elvis505/Elvis-Clinton": HOMOGRAFO,                        # spam de préstamos
    "isabwebsite/isabwebsite.github.io": ESCUELA_UNICA,
    "br568539-commits/Board-Topper-ai": AGENTE,
    "ai-padhai-sathi/ai-padhai-sathi": AGENTE,
    "nl6352394-star/Niraj": HOMOGRAFO,                          # chiste, no artefacto

    # ================= CLASE A — nombre de producto / acrónimo =================
    # --- diksha: el token ES nombre de pila; sólo DOS filas son la plataforma real ---
    "DIKSHA-NCTE/NDEAR-DIKSHA-Community": PLATAFORMA,           # DIKSHA/NDEAR de verdad
    "dicdiksha/fork-diksha-usage-metrics": DATOS,
    "milindparikh/diksha": HOMOGRAFO,                           # AWS Lambda Scheduler
    "prathameshkhade/diksha-fitness-studio": HOMOGRAFO,
    "Devkumar-parekh/satsangdiksha": HOMOGRAFO,                 # texto religioso
    "diksha-sha/Diksha_VirtualOffice_AI": HOMOGRAFO,
    "rohit01010/DikshaIITAcademy": ESCUELA_UNICA,
    "rohit01010/Project0": ESCUELA_UNICA,
    # --- swayam: plataforma MOOC nacional + nombre de pila ---
    "kishanrajput23/NPTEL-The-Joy-of-Computing-using-Python": CURSO_MATERIAL,
    "ahampriyanshu/SWAYAM-NPTEL-CEC": CURSO_MATERIAL,
    "avinashyadav16/The-Joy-of-Computing-Using-Pyhton": CURSO_MATERIAL,
    "roopeshsn/embedded-system-design-nptel": CURSO_MATERIAL,
    "Shivammittal13ai/Introduction-to-Large-Language-Models_NPTEL-2026": CURSO_MATERIAL,
    "Shivammittal13ai/Big-Data-Computing_NPTEL-2025": CURSO_MATERIAL,
    "prince-c11/intellectual-property-iit-madras": CURSO_MATERIAL,
    "me-anurag/Deep-Learning-NPTEL": CURSO_MATERIAL,
    "ada-nai/nptel-PMLTF": CURSO_MATERIAL,
    "farinaahamed06gif/swayam-exam-mcq": CURSO_MATERIAL,
    "Hackerbone/nptel-automate": PLATAFORMA,                    # herramienta SOBRE SWAYAM
    "prokunal/nptelvideosdownloader": DATOS,                    # herramienta SOBRE NPTEL
    "Poojan38380/SwayamGPT": AGENTE,
    "ARYA-mgc/Swayam_Fleet": HOMOGRAFO,                         # drones
    "soumik12345/Swayam-Self-Driving-Car": HOMOGRAFO,
    "apsknight/swayamsevak-web": HOMOGRAFO,
    "lthree/SwayamSevak": HOMOGRAFO,                            # voluntariado
    "abhishekkumar62000/SWAYAM-HEALING-PLATFORM": HOMOGRAFO,
    "MainakVerse/Swayam-YT": HOMOGRAFO,
    "MainakVerse/Swayam-What": HOMOGRAFO,
    "MainakVerse/Swayam-Shop": HOMOGRAFO,
    "upes-open/OSoC-Swayam-Bazaar": HOMOGRAFO,
    "ashu2305/swayamkriti-frontend": HOMOGRAFO,
    "Arushi0302/MockVita2-2020-Swayamvar": HOMOGRAFO,
    "Swayamgayakawad/SwayamsProjects": HOMOGRAFO,
    # --- epathshala: proyectos de curso, casi todos ---
    "asm-nasim-khan/Epathshala": PLATAFORMA,
    "abhiaz2005/EPathshala": PLATAFORMA,
    "Anushriupadhye03/ePathshala-StudentERPSystem-Dotnet": PLATAFORMA,
    "Anushriupadhye03/ePathshala-StudentERPSystem-Springboot": PLATAFORMA,
    "MD-Suhad/Bangladesh-Online-Epathshala-server": PLATAFORMA,
    "designomediaworks/ePathshalaAssist": PLATAFORMA,
    "ayeshathoi/Project-EpathShala": CURSO_MATERIAL,
    "ePathshala-org/ePathshala": CURSO_MATERIAL,
    "ePathshala-org/ePathshala-Backend": CURSO_MATERIAL,
    "neha00009/sana": ESCUELA_UNICA,
    "Bappa92/epathshala": CURSO_MATERIAL,
    # --- udise: el acrónimo del sistema nacional de datos escolares ---
    "datameet/udise_schools": DATOS,
    "thejeshgn/udise-report-data-downloader": DATOS,
    "gsidhu/udise-district-dump": DATOS,
    "gsidhu/udise-csv-data": DATOS,
    "avantifellows/India-education-data": DATOS,
    "questworthy/udise-api": DATOS,
    "UDISE-Plus/udise-school-report-reader": DATOS,
    "prashantjhaiiitdmj/bihar-secondary-transition-udise": DATOS,
    "Monike123/DropOut_Government_Data_Analysis": DATOS,
    "AvraCodes/udise-scraper": DATOS,
    "prxgyx/UDISE_School_Analysis": DATOS,
    "sudoerninja/uDiseAnalytics": DATOS,
    "jahidahmed100/assam-udise-analytics": DATOS,
    "Rajkrpaul/Data_analysis_UDISE16-17": DATOS,
    "nishant1001/UDISE-Schools-Data-Analysis": DATOS,
    "simrangopal/UDISE": DATOS,
    "vinay7py/Education-In-India": DATOS,
    "AmitKr-GitsHub/UDISE": DATOS,
    "Sarthak-Sidhant/udise": DATOS,
    "MishikaGoyal/EduSync": PLATAFORMA,
    "KARNYADA/UDISE_AOUTOMATION": PLATAFORMA,
    "TheTechnicalServer/TheTechnicalServerAutoUDisePlus": PLATAFORMA,
    "kavyasaini007/udise-automation-website": PLATAFORMA,
    "hdhss2024/UdiseAutomationbookmarklets": PLATAFORMA,
    "ajshrma/UDISE": DATOS,
    "udisepluslogin/udise-plus": ESCUELA_UNICA,   # se autodenomina «oficial» con 1★: NO se acredita

    # ================= CLASE C — transliteración =================
    # --- vidyalaya ---
    "vidyalayaone/vidyalayaone": PLATAFORMA,
    "pulkitxm/kaksha": PLATAFORMA,                              # usado en un colegio público indio
    "vinalbagaria/virtualVidyalaya": PLATAFORMA,
    "HarshNarayanJha/School-Management-Project": PLATAFORMA,
    "Priyansh2006-pt/prathmik-vidyalaya-sahayak": PLATAFORMA,
    "VidyalayaKit/vidyalayakit": PLATAFORMA,                    # paquete escolar para NEPAL
    "VARA4u-tech/Vidyalaya": AGENTE,                            # PDF -> resúmenes con IA
    "trishan9/Vidyalaya": PLATAFORMA,
    "umittal/vidyalaya": PLATAFORMA,
    "CKofficial-1797/Project-Vidyalaya": PLATAFORMA,
    "avinashsingh1095/Vidyalaya-Pulse": PLATAFORMA,
    "Sujan-Rai-426/Hamro-VidyaLaya": PLATAFORMA,
    "SRKMV-CBE/JavaTraining": CURSO_MATERIAL,
    "codevidyalaya/CodeVidyalaya.Clean": HOMOGRAFO,
    "anuparashar0507/mansa-web": HOMOGRAFO,
    "KushaRa/LMS-KaragasthalawaMV": ESCUELA_UNICA,
    "RakeshAhire/live-vidyalaya": ESCUELA_UNICA,
    # --- shiksha ---
    "microsoft/Shiksha-Copilot": AGENTE,
    "microsoft/Agentic-Shiksha": AGENTE,
    "skully-coder/shiksha-ai": AGENTE,
    "harshitSingh1/ShikshaSathi": AGENTE,
    "saad2134/shiksha-disha": AGENTE,
    "monojitgoswami69/Shiksha_Saathi": AGENTE,
    "gitaalekhyapaul/shikshak": PLATAFORMA,
    "shiksha-platform/frontend-modulefederation": PLATAFORMA,
    "shiksha-platform/shiksha-community": PLATAFORMA,
    "tekdi/shiksha-mfe": PLATAFORMA,
    "vagdonic/Shiksha-Abhiyan": PLATAFORMA,
    "Sakshichaubey14/SHIKSHADRILL_PROJECT": PLATAFORMA,
    "Axestein/shikshasoladu.ai": PLATAFORMA,
    "Mr-Ahad-Khan/ShikshaSetu": PLATAFORMA,
    "ShubhamKarampure/ShikshaSangam": PLATAFORMA,
    "TilakRathoure/EzShiksha": PLATAFORMA,
    "adityananaware2004/NeoShiksha": PLATAFORMA,
    "Aryan9901/Shiksha-Arpan-Web-Development-Challenge-": PLATAFORMA,
    "speedforce-sih17/shikshak": PLATAFORMA,
    "arhaanb/shiksha": PLATAFORMA,
    "s0UMo/ShikshaFlow": PLATAFORMA,
    "aayu5hgit/shiksha": PLATAFORMA,
    "TheScriptRailoth/SHIKSHA.TECH": PLATAFORMA,
    "Adarsh-sophos/Shiksha": DATOS,
    "abhaygc/Shiksha.com_DataScrapping": DATOS,
    "TeamShiksha/dsa-a-day": CURSO_MATERIAL,
    "TeamShiksha/join": CURSO_MATERIAL,
    "TeamShiksha/dsa-cohort-free": CURSO_MATERIAL,
    "arungudelli/python.shiksha": CURSO_MATERIAL,
    "YashviRamanuj/golang_course": CURSO_MATERIAL,
    "porwalshreyaa/Team-Shiksha-DSA-for-Bunnies": CURSO_MATERIAL,
    "indian-coder-aarush/YantraShiksha": HOMOGRAFO,             # librería de deep learning
    "ranamanish674zu/ShikshaSangam-The-Teacher-Rating-Prediction-System-": PLATAFORMA,
    # --- pathshala ---
    "Vikash-8090-Yadav/Solidity-Pathshala": CURSO_MATERIAL,
    "G1r1shCodes/PathShala_AI": AGENTE,
    "AltimaOak/Pathshala-AI": AGENTE,
    "Geek-a-Byte/Shopner-Pathshala": PLATAFORMA,                # BANGLADÉS, niños con discapacidad
    "shreyabiradar07/Pathshala": PLATAFORMA,
    "simran2104/Apni-Pathshala": PLATAFORMA,
    "F-Reza/pathshala": PLATAFORMA,
    "tushar-3549/Coding-Pathshala": PLATAFORMA,
    "Gaurab1809/E-PATHSHALA-APP-Smart-E-Learning-Platform": PLATAFORMA,
    "Gaurab1809/E-PATHSHALA-Web-Based-Smart-E-Learning-Platform": PLATAFORMA,
    "Satyam-Mishra-1/GramPathshala": PLATAFORMA,
    "SumaniqueCode/pathshala-BMS": PLATAFORMA,
    "SumaniqueCode/pathshalaTMS": PLATAFORMA,
    "sanjidtt/Pathshala_Repo": PLATAFORMA,
    "Extreme2005/Solution": PLATAFORMA,                         # Chattogram, BANGLADÉS
    "CodeWithIsmail/BigganPathshala": PLATAFORMA,               # BRAC, BANGLADÉS
    "techonair/Programming-Pathshala": CURSO_MATERIAL,
    "CSNegi27/basti-ki-pathshala-by-chaitanya": ONG_FOLLETO,
    "thesajidalam/BastiKiPathshala": ONG_FOLLETO,
    "ayushjslab/bast-ki-pathshala": ONG_FOLLETO,
    "Bijay-Shre-stha/NodeJs__Final_Project": CURSO_MATERIAL,    # Digital Pathshala, NEPAL
    "ifeeldeveloper/js-workshop": CURSO_MATERIAL,               # Digital Pathshala, NEPAL
    "maheshbasnet089/dpNotes-Slides": CURSO_MATERIAL,           # NEPAL (nepalí en la descripción)
    "jay-sambhu/Digital-pathshala-robotics": CURSO_MATERIAL,    # NEPAL
    "Dilli-Raj-Timalsina/aplus-pathshala-api": PLATAFORMA,      # NEPAL
    "devraj2018/Programming_Pathshala": CURSO_MATERIAL,
    "Ritik2703/Apni-Pathshala-": CURSO_MATERIAL,
    "sanjoyPaulPappu/webshala": CURSO_MATERIAL,
    "mdarafat1570/K-PathShala": PLATAFORMA,                      # BANGLADÉS
    "MDRobiulhassan/pathshala-plus-backend": PLATAFORMA,         # BANGLADÉS
    "MDRobiulhassan/pathshala-plus-frontend": PLATAFORMA,        # BANGLADÉS
    "nullayak/pathshala-backend": PLATAFORMA,
    "harshitgarg-03/Pathshala_Backend": PLATAFORMA,
}
