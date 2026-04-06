// ─── Fire Safety Extraction Schema ───

enum FireSafetyCategory {
  ConstructionResistance @description("Resistance au feu des structures et materiaux de construction")
  Evacuation @description("Degagements, issues de secours et evacuation des personnes")
  DetectionAlarme @description("Systemes de detection incendie et alarme")
  Desenfumage @description("Systemes de desenfumage et ventilation de securite")
  MoyensSecours @description("Moyens de secours : extincteurs, RIA, colonnes seches/humides")
  AccessibilitePompiers @description("Accessibilite des facades et voies engins pour les sapeurs-pompiers")
  InstallationsTechniques @description("Installations electriques, gaz, chauffage, ascenseurs")
  RegistreSecurite @description("Tenue et mise a jour du registre de securite")
  FormationExercices @description("Formation du personnel et exercices d'evacuation")
  ConformiteReglementaire @description("Conformite reglementaire generale ERP/IGH/Code du Travail")
}

enum FireSafetySeverity {
  Conforme @description("Le point est conforme a la reglementation")
  Observation @description("Observation mineure sans impact immediat sur la securite")
  NonConformeMineur @description("Non-conformite mineure necessitant une correction dans un delai raisonnable")
  NonConformeMajeur @description("Non-conformite majeure necessitant une action corrective immediate")
}

enum BuildingClassification {
  ERP_1 @description("ERP 1ere categorie : plus de 1500 personnes")
  ERP_2 @description("ERP 2eme categorie : 701 a 1500 personnes")
  ERP_3 @description("ERP 3eme categorie : 301 a 700 personnes")
  ERP_4 @description("ERP 4eme categorie : 300 personnes et moins, sauf 5eme categorie")
  ERP_5 @description("ERP 5eme categorie : sous les seuils fixes par le reglement")
  IGH @description("Immeuble de Grande Hauteur")
  CodeTravail @description("Batiment soumis au Code du Travail uniquement")
}

enum ERPType {
  J @description("Structures d'accueil pour personnes agees ou handicapees")
  L @description("Salles de spectacles, conferences, reunions")
  M @description("Magasins de vente, centres commerciaux")
  N @description("Restaurants et debits de boissons")
  O @description("Hotels et pensions de famille")
  P @description("Salles de danse et de jeux")
  R @description("Etablissements d'enseignement et colonies de vacances")
  S @description("Bibliotheques et centres de documentation")
  T @description("Salles d'expositions")
  U @description("Etablissements de soins")
  V @description("Etablissements de culte")
  W @description("Administrations, banques, bureaux")
  X @description("Etablissements sportifs couverts")
  Y @description("Musees")
  PA @description("Etablissements de plein air")
  CTS @description("Chapiteaux, tentes et structures")
  SG @description("Structures gonflables")
  PS @description("Parcs de stationnement couverts")
  GA @description("Gares accessibles au public")
  OA @description("Hotels-restaurants d'altitude")
  EF @description("Etablissements flottants")
  REF @description("Refuges de montagne")
}

class FireSafetyFinding {
  id string @description("Identifiant unique du constat")
  category FireSafetyCategory @description("Categorie du constat de securite incendie")
  severity FireSafetySeverity @description("Niveau de severite du constat")
  description string @description("Description detaillee du constat")
  regulatoryReference string @description("Reference reglementaire applicable (article, arrete)")
  location string? @description("Localisation dans le batiment si applicable")
  recommendation string? @description("Recommandation corrective")
  deadline string? @description("Delai de mise en conformite suggere")
}

class ConstructionDetails {
  structuralFireResistance string @description("Resistance au feu de la structure porteuse")
  compartmentation string @description("Compartimentage et isolement des locaux a risques")
  facadeMaterials string @description("Materiaux de facade et reaction au feu")
  roofing string? @description("Couverture et resistance au feu")
  fireWalls string? @description("Murs coupe-feu et portes coupe-feu")
}

class EvacuationDetails {
  exitCount string @description("Nombre et repartition des sorties")
  exitWidth string @description("Largeur des degagements en unites de passage")
  emergencyLighting string @description("Eclairage de securite et balisage")
  evacuationPlan string @description("Plans d'evacuation et consignes affichees")
  maxOccupancy string? @description("Effectif maximal autorise")
  accessibleExits string? @description("Sorties accessibles aux personnes handicapees")
}

class DetectionAlarmDetails {
  detectionSystem string @description("Type de systeme de detection incendie (SDI)")
  alarmSystem string @description("Systeme d'alarme et type (1 a 4)")
  alertSystem string @description("Systeme d'alerte des secours")
  maintenanceStatus string? @description("Etat de maintenance du systeme")
}

class SmokeControlDetails {
  smokeExtractionType string @description("Type de desenfumage (naturel/mecanique)")
  coveredAreas string @description("Zones desenfumees")
  commandSystem string @description("Commandes de desenfumage")
  compliance string? @description("Conformite IT 246 / IT 263")
}

class FirefightingMeansDetails {
  extinguishers string @description("Extincteurs : type, nombre, implantation")
  fireHoseReels string? @description("Robinets d'Incendie Armes (RIA)")
  dryRisers string? @description("Colonnes seches")
  wetRisers string? @description("Colonnes humides")
  sprinklerSystem string? @description("Systeme d'extinction automatique (sprinkleurs)")
}

class FireBrigadeAccessDetails {
  accessRoads string @description("Voies engins et voies echelles")
  facadeAccess string @description("Accessibilite des facades")
  waterSupply string @description("Poteaux et bouches d'incendie a proximite")
}

class TechnicalInstallationsDetails {
  electricalCompliance string @description("Conformite des installations electriques")
  gasCompliance string? @description("Conformite des installations gaz")
  heatingCompliance string? @description("Conformite des installations de chauffage")
  ventilationCompliance string? @description("Conformite de la ventilation/climatisation")
  elevatorCompliance string? @description("Conformite des ascenseurs et monte-charges")
}

class SafetyRegisterDetails {
  registerPresent string @description("Presence et tenue du registre de securite")
  inspectionReports string @description("Rapports de verification periodique")
  commissionReports string? @description("Avis de la commission de securite")
  lastInspectionDate string? @description("Date de la derniere visite de la commission")
}

class TrainingDetails {
  staffTraining string @description("Formation du personnel a la securite incendie")
  evacuationDrills string @description("Exercices d'evacuation realises")
  firstAidTraining string? @description("Formation aux premiers secours")
  drillFrequency string? @description("Frequence des exercices")
}

class ExtractedFireSafetyInformation {
  id string @description("Identifiant unique de l'analyse")
  buildingName string @description("Nom ou adresse du batiment")
  buildingClassification BuildingClassification? @description("Classification du batiment")
  erpType ERPType? @description("Type d'ERP si applicable")
  inspectionDate string? @description("Date de l'inspection ou du rapport")
  inspector string? @description("Nom de l'inspecteur ou organisme de controle")
  summary string @description("Resume synthetique des constats")
  findings FireSafetyFinding[] @description("Liste des constats de securite incendie")
  constructionDetails ConstructionDetails? @description("Details construction et resistance au feu")
  evacuationDetails EvacuationDetails? @description("Details degagements et evacuation")
  detectionAlarmDetails DetectionAlarmDetails? @description("Details detection et alarme")
  smokeControlDetails SmokeControlDetails? @description("Details desenfumage")
  firefightingMeansDetails FirefightingMeansDetails? @description("Details moyens de secours")
  fireBrigadeAccessDetails FireBrigadeAccessDetails? @description("Details accessibilite pompiers")
  technicalInstallationsDetails TechnicalInstallationsDetails? @description("Details installations techniques")
  safetyRegisterDetails SafetyRegisterDetails? @description("Details registre de securite")
  trainingDetails TrainingDetails? @description("Details formation et exercices")
}


function ExtractFireSafetyInfo(document: string) -> ExtractedFireSafetyInformation {
  client "GptOss120"
  prompt #"
    Analyse the following fire safety inspection document and extract all relevant
    information about building fire safety compliance.

    Identify all findings (constats) with their severity level:
    - Conforme: compliant with regulations
    - Observation: minor observation without immediate safety impact
    - NonConformeMineur: minor non-compliance requiring correction within a reasonable timeframe
    - NonConformeMajeur: major non-compliance requiring immediate corrective action

    Include regulatory references (articles from French fire safety regulations:
    ERP, IGH, Code du Travail, arretes).

    Document:
    {{ document }}

    Follow that format:
    {{ ctx.output_format }}
    JSON:
  "#
}
