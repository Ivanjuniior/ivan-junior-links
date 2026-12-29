# -*- coding: utf-8 -*-
"""Dados do site (fonte única). Cada texto pode ter versão em inglês (en).
Quando 'en' é None, a página em inglês usa o português e exibe aviso de tradução."""

def T(pt, en=None):
    return {'pt': pt, 'en': en}

PROFILE = dict(
    name='Ivan Junior',
    role=T('Analista de Redes e Comunicação de Dados', 'Network and Data Communications Analyst'),
    place=T('Bahia, Brasil', 'Bahia, Brazil'),
    lede=T('Conecto redes, software e sistemas embarcados para transformar desafios técnicos em soluções que funcionam no mundo real.',
           'I connect networks, software and embedded systems to turn technical challenges into solutions that work in the real world.'),
    summary=T('Profissional de Tecnologia da Informação com atuação em redes de computadores, infraestrutura, telecomunicações, segurança da informação e administração de sistemas e serviços. Experiência em planejamento, configuração, monitoramento, suporte, diagnóstico e otimização de infraestruturas. Desenvolve e participa de projetos de computação, automação, IoT, sistemas embarcados, eletrônica e robótica.',
              'Information technology professional working in computer networks, infrastructure, telecommunications, information security and systems administration. Experienced in planning, configuring, monitoring, supporting, diagnosing and optimising infrastructure. Develops and takes part in projects in computing, automation, IoT, embedded systems, electronics and robotics.'),
    contacts=[
        ('E-mail principal', 'contato@ivanjr.eti.br', 'mailto:contato@ivanjr.eti.br'),
        ('E-mail secundário', 'ivanbispojnr@gmail.com', 'mailto:ivanbispojnr@gmail.com'),
        ('GitHub', 'github.com/Ivanjuniior', 'https://github.com/Ivanjuniior'),
        ('LinkedIn', 'linkedin.com/in/ivan-jr', 'https://br.linkedin.com/in/ivan-jr'),
        ('Currículo Lattes', 'lattes.cnpq.br/8185628072909364', 'http://lattes.cnpq.br/8185628072909364'),
        ('ORCID', '0009-0002-1699-6669', 'https://orcid.org/0009-0002-1699-6669'),
    ],
    lattes='http://lattes.cnpq.br/8185628072909364',
    github='https://github.com/Ivanjuniior',
    linkedin='https://br.linkedin.com/in/ivan-jr',
    lattes_note=T('Informações acadêmicas complementadas a partir do Currículo Lattes exportado em 14/11/2026. Última atualização do Lattes: 02/10/2026.',
                  'Academic information compiled from the Lattes CV exported on 14/11/2026. Last Lattes update: 02/10/2026.'),
)

# Fabricantes e competências (conhecimentos)
VENDORS = [
    ('Ubiquiti', True, T('Redes sem fio, enlaces rádio e infraestrutura de acesso (UniFi).', 'Wireless networks, radio links and access infrastructure (UniFi).')),
    ('MikroTik', True, T('Roteamento, BNG e gestão de provedores de internet.', 'Routing, BNG and internet service provider management.')),
    ('Fortinet', True, T('Firewall de próxima geração, VPN e segurança perimetral.', 'Next-generation firewalls, VPN and perimeter security.')),
    ('A10', True, T('Balanceamento de carga e entrega de aplicações.', 'Load balancing and application delivery.')),
    ('Hillstone', False, T('Segurança de rede e firewall.', 'Network security and firewalls.')),
    ('Huawei', False, T('Equipamentos de rede e acesso.', 'Network and access equipment.')),
    ('Cisco', False, T('Switching, roteamento e redes corporativas.', 'Switching, routing and enterprise networks.')),
]

SKILL_GROUPS = [
    (T('Redes e acesso à Internet', 'Networking and internet access'),
     ['FTTH', 'GPON', 'MPLS', 'CGNAT', 'BNG', 'PPPoE', 'DmOS', 'Cabeamento estruturado', 'Redes ópticas', 'Sistemas de vigilância']),
    (T('Software e automação', 'Software and automation'),
     ['Linux', 'Shell Script', 'Docker', 'Git / GitHub', 'Python', 'Rust', 'C / C++']),
    (T('Embarcados e robótica', 'Embedded and robotics'),
     ['ESP32', 'Arduino', 'Raspberry Pi', 'PlatformIO', 'IoT', 'Eletrônica', 'Modelagem 3D', 'Visão computacional']),
]

AREAS = [('Ciência da Computação', 'Computer Science'), ('Sistemas de Computação', 'Computer Systems'),
         ('Telecomunicações e Processamento de Sinais', 'Telecommunications and Signal Processing'),
         ('Teleinformática', 'Teleinformatics'), ('Controle e Automação', 'Control and Automation'),
         ('Robótica e Mecatrônica', 'Robotics and Mechatronics')]

LANGUAGES = [
    (T('Inglês', 'English'), T('Compreensão e leitura razoáveis; fala e escrita pouco desenvolvidas (autodeclaração no Lattes).',
                              'Reasonable comprehension and reading; speaking and writing still developing (self-assessed in Lattes).')),
    (T('Espanhol', 'Spanish'), T('Compreensão e fala pouco desenvolvidas; leitura e escrita razoáveis.',
                                'Comprehension and speaking still developing; reading and writing reasonable.')),
]

# Experiência profissional
EXPERIENCE = [
    dict(org='CR Telecom', role=T('Analista de Redes e Comunicação de Dados', 'Network and Data Communications Analyst'),
         period=T('Nov 2014 — atual', 'Nov 2014 — present'), kind=T('Vínculo celetista', 'Full-time employee'),
         items=[
            (T('Administração, configuração, monitoramento e suporte de redes de computadores e infraestrutura de TI, incluindo ambientes de acesso à Internet.',
               'Administration, configuration, monitoring and support of computer networks and IT infrastructure, including Internet access environments.')),
            (T('Gerenciamento de equipamentos MikroTik, Cisco e Ubiquiti; tecnologias FTTH e GPON; redes ópticas, cabeamento estruturado e sistemas de vigilância.',
               'Management of MikroTik, Cisco and Ubiquiti equipment; FTTH and GPON technologies; optical networks, structured cabling and surveillance systems.')),
            (T('Implantação, manutenção, diagnóstico e otimização de infraestruturas de redes.',
               'Deployment, maintenance, diagnosis and optimisation of network infrastructure.')),
         ]),
]

# Formação acadêmica
EDUCATION = [
    dict(period=T('2022 — 2026', '2022 — 2026'), title=T('Licenciatura em Computação', 'B.Sc. in Computing'),
         org=T('Instituto Federal da Bahia (IFBA) — Campus Santo Amaro', 'Federal Institute of Bahia (IFBA) — Santo Amaro Campus'),
         note=T('Em fase final de conclusão. Registrada no Lattes desde 2017. TCC: "Desenvolvimento de um Sistema de Irrigação Automatizado, Escalável e de Baixo Custo com Inteligência Artificial e Internet das Coisas (IoT)". Orientador: Daniel dos Anjos Costa.',
                'Final stage of completion. Registered in Lattes since 2017. Thesis: "Development of an Automated, Scalable and Low-Cost Irrigation System with Artificial Intelligence and Internet of Things (IoT)". Advisor: Daniel dos Anjos Costa.')),
    dict(period=T('2022 — 2023', '2022 — 2023'), title=T('Especialização em Segurança da Informação e Gestão de TI', 'Specialisation in Information Security and IT Management'),
         org=T('Universidade Salvador (UNIFACS)', 'Universidade Salvador (UNIFACS)'), note=T('Lato sensu, 360 horas.', 'Lato sensu postgraduate, 360 hours.')),
    dict(period=T('2019 — 2022', '2019 — 2022'), title=T('Graduação em Redes de Computadores', 'B.Sc. in Computer Networks'),
         org=T('Universidade Salvador (UNIFACS)', 'Universidade Salvador (UNIFACS)'), note=None),
]

# Atuação acadêmica, extensão e representação
ACADEMIC_ROLES = [
    dict(period=T('2022 — 2024', '2022 — 2024'), kind=T('PIBID / CAPES', 'PIBID / CAPES'),
         title=T('Programa Institucional de Bolsa de Iniciação à Docência', 'Institutional Teaching Initiation Scholarship Programme'),
         text=T('Participação no subprojeto IFBA–Computação–19081, na modalidade Iniciação à Docência (novembro de 2022 a abril de 2024).',
                'Took part in subproject IFBA–Computação–19081, teaching-initiation track (November 2022 to April 2024).')),
    dict(period=T('2024', '2024'), kind=T('Representação estudantil', 'Student representation'),
         title=T('Presidente do Diretório Acadêmico de Licenciatura em Computação (DALC)', 'President of the Computing Teaching Students\' Association (DALC)'),
         text=T('Representação estudantil no IFBA Campus Santo Amaro durante 2024.', 'Student representation at IFBA Santo Amaro Campus during 2024.')),
    dict(period=T('2025 — atual', '2025 — present'), kind=T('Pesquisa', 'Research'),
         title=T('Pesquisa Aquamind — IA e controle de irrigação', 'Aquamind Research — AI and irrigation control'),
         text=T('Atuação voluntária em dois projetos de pesquisa do IFBA, com dedicação registrada de 10 horas semanais.',
                'Voluntary work on two IFBA research projects, with 10 registered weekly hours.')),
]

# Trajetória (linha do tempo da página Sobre)
TIMELINE = [
    (T('2014 — atual', '2014 — present'), T('Analista de Redes e Comunicação de Dados', 'Network and Data Communications Analyst'),
     T('CR Telecom. Redes e infraestrutura de telecomunicações, conectividade e suporte a serviços.', 'CR Telecom. Networks and telecommunications infrastructure, connectivity and service support.')),
    (T('2019 — 2022', '2019 — 2022'), T('Graduação em Redes de Computadores', 'B.Sc. in Computer Networks'), T('Universidade Salvador (UNIFACS).', 'Universidade Salvador (UNIFACS).')),
    (T('2022 — 2023', '2022 — 2023'), T('Especialização em Segurança da Informação e Gestão de TI', 'Specialisation in Information Security and IT Management'), T('UNIFACS, 360 horas.', 'UNIFACS, 360 hours.')),
    (T('2022 — 2026', '2022 — 2026'), T('Licenciatura em Computação', 'B.Sc. in Computing'), T('IFBA Campus Santo Amaro. Em fase final de conclusão.', 'IFBA Santo Amaro Campus. Final stage of completion.')),
    (T('2022 — 2024', '2022 — 2024'), T('PIBID / CAPES', 'PIBID / CAPES'), T('Iniciação à docência em Computação.', 'Teaching initiation in Computing.')),
    (T('2025 — atual', '2025 — present'), T('Pesquisa Aquamind', 'Aquamind Research'), T('IA e controle de irrigação no IFBA.', 'AI and irrigation control at IFBA.')),
]

# Certificações e formação complementar
CERTIFICATIONS = [
    ('2026', '9h', T('Switches DmOS — MPLS', 'DmOS Switches — MPLS'), 'Teracom / DATACOM'),
    ('2026', '13h', T('Redes GPON', 'GPON Networks'), 'Teracom / DATACOM'),
    ('2026', '12h', T('Switches DmOS — Layer 3', 'DmOS Switches — Layer 3'), 'Teracom / DATACOM'),
    ('2026', '4h', T('Servidores DATACOM', 'DATACOM Servers'), 'Teracom / DATACOM'),
    ('2023', '3h', T('GPON 2.0 / XGS-PON — Certificação de Configuração e Operação', 'GPON 2.0 / XGS-PON — Configuration and Operation Certification'), 'Parks'),
    ('2021', '5h', T('GPON — Certificação de Configuração e Operação', 'GPON — Configuration and Operation Certification'), 'Parks'),
    ('2021', '10h', T('Switches DmOS — Layer 2', 'DmOS Switches — Layer 2'), 'Teracom / DATACOM'),
]

# Pesquisa
RESEARCH = [
    dict(period=T('2025 — atual', '2025 — present'),
         title=T('Aprimoramento do módulo de Inteligência Artificial do sistema Aquamind', 'Improvement of the Artificial Intelligence module of the Aquamind system'),
         text=T('Projeto certificado pelo coordenador Flávio Pereira da Silva em 02/10/2026, no âmbito do Edital 05/2025/PRPGI/IFBA. Atuação voluntária com 10 horas semanais, sob orientação do pesquisador Flávio Pereira da Silva. Situação registrada no Lattes: em andamento.',
                'Project certified by coordinator Flávio Pereira da Silva on 02/10/2026, under Notice 05/2025/PRPGI/IFBA. Voluntary work, 10 hours per week, under researcher Flávio Pereira da Silva. Status in Lattes: in progress.')),
    dict(period=T('2025 — atual', '2025 — present'),
         title=T('Aprimoramento do módulo de controle de irrigação artificial do sistema Aquamind', 'Improvement of the artificial irrigation control module of the Aquamind system'),
         text=T('Projeto certificado pelo coordenador Flávio Pereira da Silva em 02/10/2026, no âmbito do Edital 05/2025/PRPGI/IFBA. Atuação voluntária com 10 horas semanais, sob orientação do pesquisador Daniel dos Anjos Costa. Situação registrada no Lattes: em andamento.',
                'Project certified by coordinator Flávio Pereira da Silva on 02/10/2026, under Notice 05/2025/PRPGI/IFBA. Voluntary work, 10 hours per week, under researcher Daniel dos Anjos Costa. Status in Lattes: in progress.')),
]
PAPERS = [
    dict(year='2026', kind=T('Trabalho completo em anais', 'Full paper in proceedings'),
         title=T('FARMER: A arquitetura de uma IA de irrigação autônoma e evolutiva', 'FARMER: The architecture of an autonomous and evolutionary AI for irrigation'),
         text=T('Ivan da Silva Bispo Junior e Daniel dos Anjos Costa. VII Seminário de Pesquisa: Integrando Pesquisa, Egressos e Autoavaliação, Feira de Santana. Anais, UFRB, 2026, p. 149–151.',
                'Ivan da Silva Bispo Junior and Daniel dos Anjos Costa. VII Research Seminar, Feira de Santana. Proceedings, UFRB, 2026, pp. 149–151.')),
    dict(year='2025', kind=T('Trabalho completo em anais · coautoria', 'Full paper in proceedings · co-authored'),
         title=T('Desenvolvimento de um Sistema de Irrigação Autônomo e Modular com uso de Inteligência Artificial e ESP8266', 'Development of an Autonomous and Modular Irrigation System using Artificial Intelligence and ESP8266'),
         text=T('XXV Escola Regional de Computação Bahia, Alagoas e Sergipe (ERBASE), Lagarto. Anais da XXV ERBASE. Sociedade Brasileira de Computação, 2025, p. 182–191.',
                'XXV Regional Computing School Bahia, Alagoas and Sergipe (ERBASE), Lagarto. Proceedings of XXV ERBASE. Brazilian Computer Society, 2025, pp. 182–191.')),
]
PRESENTATIONS = [
    ('2026', T('Desenvolvimento de um Módulo de Inteligência Artificial Preditiva para Irrigação Automatizada: Uma Abordagem MLOps', 'Development of a Predictive Artificial Intelligence Module for Automated Irrigation: An MLOps Approach')),
    ('2025', T('Aprimoramento do Módulo de Inteligência Artificial do sistema Aquamind', 'Improvement of the Artificial Intelligence module of the Aquamind system')),
    ('2024', T('Inteligência Artificial na Educação: explorando o impacto transformador da IA no processo de ensino-aprendizagem', 'Artificial Intelligence in Education: exploring the transformative impact of AI on teaching and learning')),
]
TECHNICAL_PROD = [
    ('2025', T('ADSUM — Sistema de Frequência e Certificação em Eventos (programa de computador sem registro).', 'ADSUM — Attendance and Certification System for Events (unregistered computer program).')),
    ('2024', T('Olimpíada de Redes.', 'Networking Olympiad.')),
    ('2024', T('Funcionalidades e aplicações práticas de simuladores e emuladores em redes de computadores.', 'Features and practical applications of simulators and emulators in computer networks.')),
]
EVENTS = [
    ('2026', T('XXVI Escola Regional de Computação Bahia-Alagoas-Sergipe (ERBASE 2026).', 'XXVI Regional Computing School Bahia-Alagoas-Sergipe (ERBASE 2026).')),
    ('2025', T('22ª Semana Nacional de Ciência e Tecnologia — IFBA Santo Amaro, participação e monitoria.', '22nd National Week of Science and Technology — IFBA Santo Amaro, participant and monitor.')),
    ('2024', T('21ª Semana Nacional de Ciência e Tecnologia — IFBA Santo Amaro.', '21st National Week of Science and Technology — IFBA Santo Amaro.')),
    ('2019', T('SNCT — Tecnologia assistiva nas práticas pedagógicas inclusivas.', 'SNCT — Assistive technology in inclusive teaching practices.')),
]

# Conquistas
AWARDS = [
    dict(place=T('2º lugar', '2nd place'), tag=T('Internacional · 2026', 'International · 2026'),
         event='Minoan RobotSports Competition — Grécia', event_en='Minoan RobotSports Competition — Greece',
         team=T('Equipe EngreBot, modalidade Maratona com Obstáculos, IFBA Campus Santo Amaro.', 'EngreBot team, Obstacle Course category, IFBA Santo Amaro Campus.'),
         link='https://portal.ifba.edu.br/santo-amaro/noticias-2026/equipe-engrebot-conquistou-o-2o-lugar-no-mrc-minoan-robotsports-competition-global-olympiad-realizado-na-grecia'),
    dict(place=T('1º lugar', '1st place'), tag=T('ERBASE · 2026', 'ERBASE · 2026'),
         event=T('Seguidor de Linha — Categoria Pro', 'Line Follower — Pro category'), event_en='Line Follower — Pro category',
         team=T('Equipe Origins Lab Robot, representando o IFBA Campus Santo Amaro.', 'Origins Lab Robot team, representing IFBA Santo Amaro Campus.'),
         link='https://portal.ifba.edu.br/santo-amaro/noticias-2026/a-equipe-origins-lab-robot-representa-o-ifba-santo-amaro-e-conquista-1o-lugar-na-competicao-de-seguidor-de-linha-na-categoria-pro-da-erbase-2026'),
    dict(place=T('2º lugar', '2nd place'), tag=T('Liga Nacional de Robótica · 2025', 'National Robotics League · 2025'),
         event=T('Smart Maze (Labirinto Autônomo)', 'Smart Maze (Autonomous Maze)'), event_en='Smart Maze (Autonomous Maze)',
         team=T('Equipe EngreBot, em São Luís (MA).', 'EngreBot team, São Luís (MA).'),
         link='https://portal.ifba.edu.br/dgcom/defeso-eleitoral/noticiasdefeso2026/estudantes-do-campus-santo-amaro-conquistam-segundo-lugar-na-liga-nacional-de-robotica'),
    dict(place=T('4 troféus', '4 trophies'), tag=T('RoboSummit · 2026', 'RoboSummit · 2026'),
         event=T('RoboSummit — etapa nacional', 'RoboSummit — national stage'), event_en='RoboSummit — national stage',
         team=T('Equipe Origins Lab Robot: Cabo de Guerra, Desafio Surpresa, Maratona e Labirinto, com classificação para a etapa internacional.',
                'Origins Lab Robot team: Tug of War, Surprise Challenge, Obstacle Course and Maze, with qualification for the international stage.'),
         link='https://portal.ifba.edu.br/santo-amaro/noticias-2026/equipe-origins-lab-robot-participou-da-etapa-nacional-do-robosummit-e-garante-classificacao-para-a-etapa-internacional-na-grecia-e-malasia'),
    dict(place=T('2º lugar', '2nd place'), tag=T('Huawei ICT Competition · 2025–2026', 'Huawei ICT Competition · 2025–2026'),
         event=T('Trilha de Inovação — Projeto Percepta', 'Innovation Track — Percepta Project'), event_en='Innovation Track — Percepta Project',
         team=T('Solução assistiva wearable com IA para detecção de objetos e feedback de áudio em tempo real. Prêmio de R$ 16.000,00 para a equipe, etapa nacional.',
                'Assistive wearable with AI for object detection and real-time audio feedback. R$ 16,000 award for the team, national stage.'),
         link='https://portal.ifba.edu.br/santo-amaro/noticias-2026/ifba-conquista-destaque-nacional-na-huawei-ict-competition-202520132026-com-o-projeto-percepta', project='percepta'),
    dict(place=T('3º lugar', '3rd place'), tag=T('Recôncavo Robot Challenge', 'Recôncavo Robot Challenge'),
         event=T('Modalidade Follow Line', 'Follow Line category'), event_en='Follow Line category',
         team=T('Evento organizado pelo IEEE RAS UFRB.', 'Event organised by IEEE RAS UFRB.'), link=None),
]
AWARDS_NOTE = T('Os resultados pertencem às equipes e competições indicadas; não representam resultados individuais isolados.',
                'Results belong to the teams and competitions named; they do not represent isolated individual results.')

# Projetos (estudos de caso)
PROJECTS = [
  dict(slug='percepta', tag=T('IA · Tecnologia assistiva · Huawei', 'AI · Assistive technology · Huawei'),
       title=T('Percepta — Smart Wearable', 'Percepta — Smart Wearable'),
       summary=T('Capacete inteligente com IA para detecção de objetos e feedback de áudio em tempo real. 2º lugar na Trilha de Inovação.',
                 'Smart helmet with AI for object detection and real-time audio feedback. 2nd place in the Innovation Track.'),
       image='https://portal.ifba.edu.br/santo-amaro/ensino/img/2026/equipe-percepta/2_huawei_ict_competition_2025_2026_projeto_percepta.jpeg',
       image_alt=T('Equipe do projeto Percepta recebendo o segundo lugar na Trilha de Inovação da Huawei ICT Competition 2025–2026',
                   'Percepta team receiving second place in the Huawei ICT Competition 2025–2026 Innovation Track'),
       sections=[
         (T('O desafio', 'The challenge'), T('O Percepta foi desenvolvido para ajudar pessoas com deficiência visual a interpretar o ambiente. O dispositivo é um wearable inteligente, apresentado como capacete, que utiliza IA para detectar objetos e fornecer retorno por áudio em tempo real.', None)),
         (T('Arquitetura e abordagem', 'Architecture and approach'), T('A solução utiliza uma arquitetura híbrida, combinando Cloud e Edge Computing. O desenvolvimento envolveu programação, integração dos componentes e ciclos intensivos de testes.', None)),
         (T('Equipe', 'Team'), T('Projeto desenvolvido por Ivan da Silva Bispo Junior, Anne Carolliny Francisca Oliveira e Hilquias Rodrigues de Oliveira, sob orientação do professor Daniel dos Anjos Costa, no IFBA Campus Santo Amaro.', None)),
         (T('Reconhecimento', 'Recognition'), T('2º lugar na Trilha de Inovação da Huawei ICT Competition 2025–2026, na etapa nacional realizada em Brasília. Prêmio de R$ 16.000,00 para a equipe.', None)),
       ],
       tech=['Inteligência Artificial', 'Computer Vision', 'Edge Computing', 'Cloud Computing', 'Wearable', 'Acessibilidade'],
       links=[(T('Matéria do IFBA', 'IFBA news'), 'https://portal.ifba.edu.br/santo-amaro/noticias-2026/ifba-conquista-destaque-nacional-na-huawei-ict-competition-202520132026-com-o-projeto-percepta')]),
  dict(slug='irrigacao-iot', tag=T('TCC · IoT · Automação', 'Capstone · IoT · Automation'),
       title=T('Ceres — Irrigação inteligente', 'Ceres — Smart irrigation'),
       summary=T('Projeto de conclusão de curso: sistema de irrigação automatizada com Internet das Coisas.', 'Final undergraduate project: automated irrigation system with the Internet of Things.'),
       image=None,
       sections=[
         (T('Visão geral', 'Overview'), T('O Ceres nasceu como trabalho de conclusão de curso e integra sensores, conectividade e automação para apoiar o processo de irrigação. O projeto evoluiu em versões sucessivas, com uma versão 19 consolidada e funcional. A implementação reúne serviços e componentes de software associados ao sistema IoT.', None)),
       ],
       tech=['IoT', 'Sensores', 'Automação', 'Microcontroladores'], links=[]),
  dict(slug='seguidor-de-linha', tag=T('Robótica móvel', 'Mobile robotics'),
       title=T('Robô seguidor de linha', 'Line-following robot'),
       summary=T('Plataforma competitiva com ESP32, sensores infravermelhos, PID e motores com encoder.', 'Competitive platform with ESP32, infrared sensors, PID and encoder motors.'),
       image='https://portal.ifba.edu.br/santo-amaro/ensino/img/2026/equipe-engrebot/equipe-engrebot.jpg/%40%40images/74234db8-e5bd-4ed7-a3f9-82e1e122f3eb.jpeg',
       image_alt=T('Equipe EngreBot com robôs', 'EngreBot team with robots'),
       sections=[
         (T('Visão geral', 'Overview'), T('O projeto reúne desenvolvimento de firmware, eletrônica embarcada e ajustes mecânicos para uma plataforma móvel autônoma. A base utiliza ESP32, conjunto de sensores de linha, motores DC com encoder e estratégias de controle para acompanhar o percurso. O trabalho também envolveu integração de sensores de distância e navegação para situações de competição.', None)),
       ],
       tech=['ESP32', 'PID', 'Sensores IR', 'Motores N20', 'Encoders', 'VL53L0X', 'MPU6050'], links=[]),
  dict(slug='apriltag', tag=T('Visão computacional', 'Computer vision'),
       title=T('ESP32-CAM + AprilTag', 'ESP32-CAM + AprilTag'),
       summary=T('Detecção de marcadores AprilTag 36H11 com câmera embarcada.', 'Detection of AprilTag 36H11 markers with an embedded camera.'),
       image=None,
       sections=[
         (T('Visão geral', 'Overview'), T('A experiência explora detecção visual embarcada usando uma ESP32-CAM. O projeto partiu de uma implementação funcional baseada em repositório público e avançou com ajustes nos parâmetros do detector para melhorar a identificação dos marcadores AprilTag 36H11.', None)),
       ],
       tech=['ESP32-CAM', 'AprilTag 36H11', 'C/C++', 'Visão computacional'], links=[]),
  dict(slug='dashboard-climatico', tag=T('IoT · Telemetria', 'IoT · Telemetry'),
       title=T('Dashboard climático', 'Climate dashboard'),
       summary=T('ESP32 Super Mini, DHT11 e OLED para leitura de temperatura e umidade.', 'ESP32 Super Mini, DHT11 and OLED to read temperature and humidity.'),
       image=None,
       sections=[
         (T('Visão geral', 'Overview'), T('O sistema coleta dados ambientais usando um módulo DHT11 conectado a uma ESP32 Super Mini e apresenta informações em display OLED. O firmware foi organizado com VS Code e PlatformIO, incluindo configuração de pinos e parâmetros de fuso horário para a região de Bahia.', None)),
       ],
       tech=['ESP32 Super Mini', 'DHT11', 'OLED SSD1306', 'PlatformIO', 'C++'], links=[]),
  dict(slug='infraestrutura', tag=T('Infraestrutura · DevOps', 'Infrastructure · DevOps'),
       title=T('Ferramentas para redes', 'Tools for networks'),
       summary=T('Aplicações e ambientes de apoio à administração de redes, APIs, bancos e containers.', 'Applications and environments supporting network administration, APIs, databases and containers.'),
       image=None,
       sections=[
         (T('Visão geral', 'Overview'), T('A frente de infraestrutura reúne ambientes containerizados, APIs, bancos de dados e serviços Linux. Entre os estudos estão aplicações web para apoio à operação e o desenvolvimento de serviços em Rust com Axum, MariaDB e Docker Compose.', None)),
       ],
       tech=['Linux', 'Docker', 'Nginx', 'PHP', 'PostgreSQL', 'Redis', 'Rust', 'Axum', 'MariaDB'], links=[]),
  dict(slug='modelagem-3d', tag=T('Fabricação digital', 'Digital fabrication'),
       title=T('Modelagem e impressão 3D', '3D modelling and printing'),
       summary=T('Peças funcionais, suportes, gabinetes e protótipos para projetos eletrônicos e robóticos.', 'Functional parts, brackets, enclosures and prototypes for electronics and robotics projects.'),
       image=None,
       sections=[
         (T('Visão geral', 'Overview'), T('A fabricação digital complementa os projetos de eletrônica e robótica com peças sob medida, suportes e gabinetes. O processo inclui modelagem, ajustes dimensionais, preparação de arquivos STL e testes de impressão.', None)),
       ],
       tech=['CAD', 'STL', 'Impressão 3D', 'PETG', 'Prototipagem'], links=[]),
]
PROJECT_STATUS = T('Esta página é o ponto de partida do estudo de caso. Diagramas, fotos do protótipo, código, testes e resultados podem ser acrescentados conforme o projeto for documentado.',
                   'This page is the starting point for the case study. Diagrams, prototype photos, code, tests and results will be added as the project is documented.')

# Laboratório (anotações técnicas)
ARTICLES = [
  dict(slug='apriltag-esp32cam', kicker=T('ESP32 · Visão computacional', 'ESP32 · Computer vision'),
       title=T('Detecção AprilTag 36H11 com ESP32-CAM', 'AprilTag 36H11 detection with ESP32-CAM'),
       summary=T('Visão geral da plataforma, do marcador utilizado e dos ajustes do detector embarcado.', 'Overview of the platform, the marker used and the embedded detector adjustments.'),
       sections=[
         (T('Objetivo', 'Goal'), T('Utilizar uma ESP32-CAM para identificar marcadores AprilTag da família 36H11. O experimento ajuda a explorar visão computacional em hardware com recursos limitados.', None)),
         (T('Etapas do trabalho', 'Steps'), T('Preparar a placa e validar a captura de imagens. Integrar a implementação do detector. Ajustar parâmetros do detector e observar as detecções. Registrar condições de iluminação, distância e estabilidade.', None)),
         (T('O que documentar', 'What to document'), T('Versão do firmware, parâmetros usados, taxa de detecção, distância de leitura e limitações de processamento.', None)),
       ]),
  dict(slug='dashboard-dht11', kicker=T('ESP32 · Sensores', 'ESP32 · Sensors'),
       title=T('Dashboard climático com DHT11 e OLED', 'Climate dashboard with DHT11 and OLED'),
       summary=T('Organização do projeto com PlatformIO, leitura ambiental e apresentação local.', 'Project organisation with PlatformIO, environmental reading and local display.'),
       sections=[
         (T('Hardware', 'Hardware'), T('O protótipo utiliza ESP32 Super Mini, módulo DHT11 e display OLED SSD1306. O conjunto permite acompanhar temperatura e umidade localmente.', None)),
         (T('Ambiente de desenvolvimento', 'Development environment'), T('O firmware foi desenvolvido no VS Code com PlatformIO. A configuração de pinos fica centralizada no código para facilitar manutenção e evolução.', None)),
         (T('Próximos testes', 'Next tests'), T('Comparar leituras com instrumento de referência, observar estabilidade das medições e registrar comportamento após longos períodos ligado.', None)),
       ]),
  dict(slug='seguidor-de-linha', kicker=T('Robótica · Controle', 'Robotics · Control'),
       title=T('Seguidor de linha: sensores, PID e encoder', 'Line follower: sensors, PID and encoder'),
       summary=T('Componentes de uma plataforma móvel e os desafios de calibração e controle.', 'Components of a mobile platform and the challenges of calibration and control.'),
       sections=[
         (T('Percepção', 'Sensing'), T('O conjunto de sensores infravermelhos mede a posição relativa da linha e fornece a informação usada pelo controlador.', None)),
         (T('Controle', 'Control'), T('O PID corrige a diferença entre a posição desejada e a posição lida pelo sensor. A calibração e a resposta dos motores influenciam diretamente o comportamento.', None)),
         (T('Odometria', 'Odometry'), T('Encoders permitem estimar deslocamento e velocidade. A calibração mecânica, o diâmetro das rodas e a contagem de pulsos são importantes para repetibilidade.', None)),
       ]),
  dict(slug='linux-docker', kicker=T('Linux · Infraestrutura', 'Linux · Infrastructure'),
       title=T('Automação e serviços com Linux e Docker', 'Automation and services with Linux and Docker'),
       summary=T('Uma visão prática de ambientes containerizados, APIs e serviços de apoio à infraestrutura.', 'A practical view of containerised environments, APIs and infrastructure support services.'),
       sections=[
         (T('Containers como unidades de serviço', 'Containers as service units'), T('Docker Compose permite descrever aplicações compostas por múltiplos serviços, como proxy reverso, API, banco de dados e cache.', None)),
         (T('Operação e manutenção', 'Operation and maintenance'), T('É importante manter configurações, volumes, portas, logs e redes de containers organizados. A automação com Shell Script reduz tarefas repetitivas e ajuda a padronizar procedimentos.', None)),
         (T('Boas práticas', 'Good practices'), T('Separar configuração e código. Persistir dados em volumes apropriados. Evitar expor serviços internos sem necessidade. Registrar procedimentos de backup e recuperação.', None)),
       ]),
]
ARTICLE_STATUS = T('Anotação técnica inicial. O conteúdo será ampliado com código, medições, imagens e decisões de implementação à medida que os registros do projeto forem publicados.',
                   'Initial technical note. Content will be expanded with code, measurements, images and implementation decisions as project records are published.')

# Galeria
GALLERY = [
  dict(title=T('Projeto Percepta', 'Percepta project'), kicker='Huawei ICT · Percepta', text=T('Reconhecimento na Trilha de Inovação.', 'Recognition in the Innovation Track.'),
       image='https://portal.ifba.edu.br/santo-amaro/ensino/img/2026/equipe-percepta/2_huawei_ict_competition_2025_2026_projeto_percepta.jpeg', link='projetos/percepta.html'),
  dict(title=T('Equipe EngreBot', 'EngreBot team'), kicker='Robótica · LNR', text=T('Registro institucional da equipe e seus robôs.', 'Institutional record of the team and its robots.'),
       image='https://portal.ifba.edu.br/santo-amaro/ensino/img/2026/equipe-engrebot/equipe-engrebot.jpg/%40%40images/74234db8-e5bd-4ed7-a3f9-82e1e122f3eb.jpeg',
       link='https://portal.ifba.edu.br/dgcom/defeso-eleitoral/noticiasdefeso2026/estudantes-do-campus-santo-amaro-conquistam-segundo-lugar-na-liga-nacional-de-robotica', external=True),
  dict(title=T('Ceres', 'Ceres'), kicker='IoT · TCC', text=T('Sistema de irrigação automatizada.', 'Automated irrigation system.'), image=None, link='projetos/irrigacao-iot.html'),
  dict(title=T('Seguidor de linha', 'Line follower'), kicker=T('Robótica', 'Robotics'), text=T('Firmware, sensores e controle PID.', 'Firmware, sensors and PID control.'), image=None, link='projetos/seguidor-de-linha.html'),
]

# Currículo (resumo impresso)
CV_NOTE = T('Fonte acadêmica: Currículo Lattes exportado em 14/11/2026. Confira o registro atualizado no CNPq.',
            'Academic source: Lattes CV exported on 14/11/2026. Check the updated record at CNPq.')
