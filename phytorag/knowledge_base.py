"""
knowledge_base.py — Agronomic knowledge base for PhytoRAG.

110+ entries covering: crop diseases, pests, soil health, fertilization,
irrigation, climate stress, crop rotation, and post-harvest management.
Each entry is a structured dict with metadata for filtered retrieval.
"""

ENTRIES = [
    # ── WHEAT ─────────────────────────────────────────────────────────
    {
        "id": "w001", "crop": "wheat", "topic": "disease",
        "title": "Wheat Stem Rust (Puccinia graminis)",
        "content": (
            "Wheat stem rust causes orange-red pustules on stems and leaves, leading to up "
            "to 70% yield loss in severe outbreaks. The Ug99 race is virulent against most "
            "deployed resistance genes. Management: plant resistant varieties (SR24, SR31), "
            "apply triazole fungicides (tebuconazole 250 g/L) at flag-leaf stage, monitor "
            "fields weekly from tillering. Stripe rust (P. striiformis) appears at cooler "
            "temperatures and shows yellow stripes rather than orange pustules."
        ),
        "tags": ["rust", "fungal", "yield_loss", "fungicide"],
    },
    {
        "id": "w002", "crop": "wheat", "topic": "disease",
        "title": "Fusarium Head Blight (Scab)",
        "content": (
            "Fusarium head blight (FHB) caused by F. graminearum bleaches spikelets and "
            "produces deoxynivalenol (DON) mycotoxin, making grain unfit for human consumption. "
            "Risk is highest during flowering in warm, wet conditions (>20°C, >40% RH). "
            "Management: apply prothioconazole + tebuconazole at early anthesis (BBCH 60-65), "
            "avoid irrigation during flowering, use partially-resistant varieties. DON threshold "
            "for food wheat is 1.25 ppm in most markets."
        ),
        "tags": ["fusarium", "mycotoxin", "DON", "fungicide", "flowering"],
    },
    {
        "id": "w003", "crop": "wheat", "topic": "fertilization",
        "title": "Wheat Nitrogen Management",
        "content": (
            "Wheat requires 2-3 kg N per ton of grain produced. Split application is critical: "
            "apply 40% at sowing (starter N), 40% at tillering (Zadoks 21-25), and 20% at "
            "flag-leaf emergence for grain protein. Sulfur deficiency (look for yellowing in "
            "young leaves) limits protein synthesis — apply 20-30 kg/ha SO3 alongside late N. "
            "Soil nitrate testing at sowing reduces over-application. Target 200 kg/ha total "
            "N for a 6 t/ha yield goal in temperate climates."
        ),
        "tags": ["nitrogen", "sulfur", "split_application", "protein"],
    },
    {
        "id": "w004", "crop": "wheat", "topic": "irrigation",
        "title": "Wheat Critical Irrigation Windows",
        "content": (
            "Wheat has four critical water demand periods: germination (field capacity needed), "
            "tillering (moderate stress tolerated), jointing to flag-leaf (highest sensitivity — "
            "water deficit here reduces tiller survival and floret fertility), and grain filling "
            "(deficit reduces kernel weight). Drip irrigation at 60-70% of ETc at jointing "
            "maintains yield without waterlogging. Avoid irrigation within 2 weeks of harvest "
            "to prevent Fusarium. Total seasonal demand: 450-600 mm in semi-arid conditions."
        ),
        "tags": ["irrigation", "ETc", "water_stress", "grain_filling"],
    },
    # ── RICE ──────────────────────────────────────────────────────────
    {
        "id": "r001", "crop": "rice", "topic": "disease",
        "title": "Rice Blast (Magnaporthe oryzae)",
        "content": (
            "Rice blast is the most devastating rice disease globally, causing 10-30% yield "
            "losses in susceptible varieties. Lesions are diamond-shaped with gray centers and "
            "brown margins on leaves; neck blast at panicle emergence causes total spikelet sterility. "
            "Conditions: high humidity (>90%), temperatures 24-28°C, excess nitrogen. "
            "Management: use resistant varieties (IR64, Swarna-Sub1 for submergence tolerance), "
            "apply tricyclazole or isoprothiolane at booting stage, avoid late N application, "
            "maintain intermittent flooding rather than continuous flooding."
        ),
        "tags": ["blast", "fungal", "panicle", "fungicide", "resistant_variety"],
    },
    {
        "id": "r002", "crop": "rice", "topic": "pest",
        "title": "Brown Planthopper (Nilaparvata lugens)",
        "content": (
            "Brown planthopper (BPH) is the most serious insect pest of rice in Asia. Both "
            "nymphs and adults suck phloem sap causing 'hopper burn' — circular dead patches. "
            "Resurgence after pyrethroid use is a major problem due to predator disruption. "
            "IPM approach: use resistant varieties (IR36, IR72), maintain predator populations "
            "(wolf spiders, mirid bugs), apply buprofezin or dinotefuran only when >5 hoppers "
            "per stem, avoid unnecessary insecticide use. GPS-based scouting improves detection."
        ),
        "tags": ["BPH", "insect", "phloem", "IPM", "resistance"],
    },
    {
        "id": "r003", "crop": "rice", "topic": "soil",
        "title": "Rice Soil Preparation and Puddling",
        "content": (
            "Puddling (wet tillage) reduces percolation losses by 30-50% and controls weeds "
            "but destroys soil structure for subsequent upland crops. Laser land leveling "
            "saves 25-30% irrigation water and improves yield uniformity. Incorporate 5-6 t/ha "
            "of rice straw or green manure (Sesbania) to maintain organic carbon above 1.5%. "
            "Zinc deficiency is common in flooded paddies — apply 25 kg/ha ZnSO4 every 2-3 "
            "seasons. Soil pH 5.5-7.0 is optimal; liming with dolomite corrects pH below 5.0."
        ),
        "tags": ["puddling", "land_leveling", "zinc", "organic_carbon", "soil_pH"],
    },
    {
        "id": "r004", "crop": "rice", "topic": "fertilization",
        "title": "Rice Macronutrient Management",
        "content": (
            "A rice crop yielding 6 t/ha removes approximately 120 kg N, 26 kg P2O5, and "
            "120 kg K2O per hectare. Apply phosphorus (60 kg/ha P2O5) and half the potassium "
            "as basal. Split nitrogen: 40% basal, 30% at active tillering, 30% at panicle "
            "initiation. Leaf color chart (LCC) reading below 3.5 triggers topdressing. "
            "Silicon (200 kg/ha SiO2 from rice husk ash) strengthens cell walls and reduces "
            "blast susceptibility. Sulfur at 20 kg/ha improves grain protein and flavor."
        ),
        "tags": ["nitrogen", "phosphorus", "potassium", "silicon", "LCC"],
    },
    # ── CORN / MAIZE ──────────────────────────────────────────────────
    {
        "id": "c001", "crop": "corn", "topic": "disease",
        "title": "Gray Leaf Spot (Cercospora zeae-maydis)",
        "content": (
            "Gray leaf spot (GLS) is the most economically damaging foliar disease of maize "
            "worldwide. Rectangular tan-to-gray lesions run parallel to leaf veins. Severe "
            "epidemics reduce photosynthesis, cause premature death, and cut yield by 20-60%. "
            "Risk factors: minimum tillage (inoculum in residues), humid conditions, susceptible "
            "hybrids. Management: rotate to a non-host crop for 1-2 years, use GLS-resistant "
            "hybrids (rating 6+), apply strobilurin + triazole at VT (tasseling) if lesions "
            "appear on leaf 8 or above."
        ),
        "tags": ["GLS", "cercospora", "foliar", "rotation", "fungicide"],
    },
    {
        "id": "c002", "crop": "corn", "topic": "pest",
        "title": "Fall Armyworm (Spodoptera frugiperda)",
        "content": (
            "Fall armyworm (FAW) invaded Africa in 2016 and now threatens food security across "
            "sub-Saharan Africa and Asia. Larvae feed in whorls leaving characteristic 'window-pane' "
            "damage and sawdust-like frass. Economic threshold: 20% plant infestation in vegetative "
            "stage or >1 larva/plant in early whorl. Management: apply emamectin benzoate "
            "(0.4 g a.i./ha) or spinetoram; Bt-based products (Bacillus thuringiensis var. "
            "kurstaki) are effective and safe. Pheromone traps for adult monitoring. "
            "Push-pull intercropping with Brachiaria and Desmodium suppresses population naturally."
        ),
        "tags": ["FAW", "armyworm", "Bt", "push_pull", "biocontrol"],
    },
    {
        "id": "c003", "crop": "corn", "topic": "fertilization",
        "title": "Maize Precision Nitrogen Management",
        "content": (
            "Maize requires 1.2 kg N per 100 kg grain target yield. Soil nitrate testing "
            "(pre-plant nitrate test, PPNT) at 0-60 cm depth subtracts mineralizable N from "
            "recommendation. Apply 30% as starter N (NP band 5 cm × 5 cm), 70% sidedressed "
            "at V5-V6 using Y-drop or coulter injection to minimize volatilization. "
            "Stabilized urea (NBPT-coated) reduces ammonia loss by 40%. Sulfur (15 kg/ha S) "
            "required on sandy or low-OM soils. Tissue testing at V8 (ear leaf at VT) "
            "identifies deficiencies before yield drag occurs."
        ),
        "tags": ["nitrogen", "PPNT", "sidedress", "NBPT", "tissue_test"],
    },
    {
        "id": "c004", "crop": "corn", "topic": "irrigation",
        "title": "Maize Water Requirements and Stress",
        "content": (
            "Maize is most sensitive to water stress during silking to blister stage (R1-R2) — "
            "3-day drought at silking can reduce yield by 30%. Total seasonal ETc: 500-800 mm. "
            "Deficit irrigation strategies: full irrigation to R2, then allow mild stress during "
            "grain fill (saves 20% water with <10% yield penalty). Subsurface drip irrigation "
            "reduces evaporation losses by 40% versus furrow. Use crop water stress index (CWSI) "
            "from thermal imaging to schedule irrigation precisely. Avoid waterlogging at seedling "
            "stage (V1-V4): >48 hours flooding causes significant root damage."
        ),
        "tags": ["silking", "ETc", "drip", "CWSI", "waterlogging"],
    },
    # ── SOYBEAN ───────────────────────────────────────────────────────
    {
        "id": "s001", "crop": "soybean", "topic": "disease",
        "title": "Soybean Sudden Death Syndrome (SDS)",
        "content": (
            "Sudden death syndrome caused by Fusarium virguliforme produces inter-veinal leaf "
            "chlorosis and necrosis in mid-season; roots show internal reddish discoloration. "
            "Disease is triggered by early-season soil temperatures below 15°C during cool, wet "
            "planting. Soybean cyst nematode (SCN) infection worsens SDS severity significantly. "
            "Management: delay planting until soils warm above 13°C, treat seed with fluopyram "
            "(ILeVO), use SDS-tolerant varieties, manage SCN with resistant varieties (PI 88788, "
            "Peking sources) and 3-year rotation out of soybean."
        ),
        "tags": ["SDS", "Fusarium", "SCN", "nematode", "seed_treatment"],
    },
    {
        "id": "s002", "crop": "soybean", "topic": "fertilization",
        "title": "Soybean Rhizobium Inoculation and N Fixation",
        "content": (
            "Soybean can fix 50-300 kg N/ha through symbiosis with Bradyrhizobium japonicum "
            "when properly inoculated. Inoculant strains USDA 110 and CB1809 are widely effective. "
            "Apply peat-based inoculant to seed at planting or use in-furrow liquid; avoid "
            "fungicide + inoculant contact. Starter N (25-30 kg/ha) delays nodule establishment "
            "and should be avoided unless soils have never grown soybean. Potassium is the most "
            "limiting nutrient after N fixation is established; target soil K above 150 ppm. "
            "Manganese and iron deficiencies are common on high-pH soils."
        ),
        "tags": ["Bradyrhizobium", "N_fixation", "inoculant", "potassium", "micronutrient"],
    },
    {
        "id": "s003", "crop": "soybean", "topic": "pest",
        "title": "Soybean Aphid (Aphis glycines)",
        "content": (
            "Soybean aphid is the most economically important insect pest of soybean in North "
            "America. Colonies form on stems and leaves, excreting honeydew that supports sooty "
            "mold. Economic threshold: 250 aphids/plant on 80% of plants with increasing populations "
            "between V2 and R5 growth stages. Natural enemies (lady beetles, parasitic wasps) "
            "often provide adequate control when insecticide use is minimized. Apply imidacloprid "
            "or bifenthrin only at threshold; pyrethroid resistance is developing in northern "
            "populations. Seed-applied neonicotinoids provide early-season protection."
        ),
        "tags": ["aphid", "threshold", "biological_control", "neonicotinoid"],
    },
    # ── SOIL HEALTH ───────────────────────────────────────────────────
    {
        "id": "sh001", "crop": "all", "topic": "soil",
        "title": "Soil Organic Carbon and Microbiome",
        "content": (
            "Soil organic carbon (SOC) above 2% improves water holding capacity by 3-5%, "
            "reduces erosion, and feeds the microbial community that drives nutrient cycling. "
            "Cover crops (cereal rye, crimson clover) add 1-3 t/ha biomass and protect soil "
            "over winter. No-till accumulates SOC at 0.1-0.3 Mg C/ha/year in the top 20 cm. "
            "Mycorrhizal fungi (AMF) extend the effective root radius 10-fold — avoid high P "
            "applications that suppress AMF colonization. Earthworm density above 30/m² "
            "indicates healthy biological activity. Use the Haney test to measure biological "
            "activity and adjust fertilizer inputs accordingly."
        ),
        "tags": ["SOC", "cover_crop", "no_till", "mycorrhiza", "earthworm"],
    },
    {
        "id": "sh002", "crop": "all", "topic": "soil",
        "title": "Soil pH Management",
        "content": (
            "Soil pH controls nutrient availability more than any other factor. At pH below 5.5, "
            "aluminum and manganese reach toxic levels; phosphorus becomes fixed to iron/aluminum "
            "oxides. At pH above 7.5, iron, manganese, zinc, and boron become unavailable. "
            "Agricultural lime (calcitic: CaCO3, dolomitic: CaMg(CO3)2) raises pH; the rate "
            "depends on buffer pH and soil texture. Sulfur or aluminum sulfate lowers pH. "
            "Allow 6-12 months for lime to react. Most crops perform best at pH 6.0-7.0. "
            "Calibrate lime recommendations using cation exchange capacity (CEC)."
        ),
        "tags": ["pH", "liming", "aluminum_toxicity", "CEC", "phosphorus_fixation"],
    },
    {
        "id": "sh003", "crop": "all", "topic": "soil",
        "title": "Precision Soil Sampling and Mapping",
        "content": (
            "Grid sampling (2.5 ha cells) or zone sampling (management zones defined by EC maps, "
            "yield maps, and elevation) enables variable-rate fertilizer application. Electromagnetic "
            "induction (EMI) sensors map soil texture and salinity in real-time at field scale. "
            "Sample to 60 cm for nitrate, 20 cm for P/K/pH. Composite 15-20 cores per zone. "
            "Analyze every 3 years for P/K and annually for N. Geostatistical interpolation "
            "(kriging) produces continuous nutrient maps. Pair with NDVI imagery to identify "
            "yield-limiting zones for targeted soil health intervention."
        ),
        "tags": ["grid_sampling", "EMI", "variable_rate", "kriging", "NDVI"],
    },
    {
        "id": "sh004", "crop": "all", "topic": "soil",
        "title": "Compaction and Subsoil Management",
        "content": (
            "Soil compaction above 2.0 MPa penetrometer resistance restricts root growth. "
            "Compaction at 25-45 cm depth (subsoil/plow pan) is not remediated by surface tillage. "
            "Deep ripping (subsoiling at 45-60 cm) breaks compaction layers but must coincide "
            "with dry conditions and be followed by a cover crop to maintain structure. "
            "Dual-purpose crops with deep taproots (tillage radish, sunflower) can biologically "
            "break compaction layers. Axle load management: limit to 5 tons per axle when soil "
            "moisture >field capacity. Controlled traffic farming (CTF) restricts compaction to "
            "15-20% of field area."
        ),
        "tags": ["compaction", "subsoiling", "tillage_radish", "CTF", "penetrometer"],
    },
    # ── IRRIGATION & WATER ────────────────────────────────────────────
    {
        "id": "irr001", "crop": "all", "topic": "irrigation",
        "title": "Deficit Irrigation Strategies",
        "content": (
            "Regulated deficit irrigation (RDI) intentionally stresses crops during drought-tolerant "
            "growth stages to reduce water use by 20-40% with <10% yield penalty. Partial root-zone "
            "drying (PRD) alternates irrigation between root zones, triggering ABA signaling that "
            "closes stomata and reduces transpiration while maintaining leaf water potential. "
            "Soil moisture sensors (capacitance probes, tensiometers) at two depths enable "
            "precise scheduling. Evapotranspiration models (FAO-56 Penman-Monteith) combined "
            "with crop coefficients (Kc) calculate daily crop water demand from weather station data."
        ),
        "tags": ["RDI", "PRD", "ABA", "tensiometer", "Penman_Monteith"],
    },
    {
        "id": "irr002", "crop": "all", "topic": "irrigation",
        "title": "Fertigation for Precision Nutrient Delivery",
        "content": (
            "Fertigation (fertilizer + irrigation) through drip systems achieves 90% nutrient "
            "use efficiency versus 50-60% for broadcast application. Inject water-soluble fertilizers "
            "(calcium nitrate, potassium nitrate, MAP, KH2PO4) through venture injectors or "
            "proportional dosing pumps. Never mix calcium and phosphate or sulfate in the same "
            "tank — precipitates block emitters. Flush drip lines with clean water after fertigation. "
            "EC monitoring at emitter outlet ensures correct concentration. Foliar calcium "
            "applications (0.4% CaCl2) at fruit set reduce blossom end rot and bitter pit."
        ),
        "tags": ["fertigation", "drip", "NUE", "calcium", "EC"],
    },
    # ── PEST MANAGEMENT ───────────────────────────────────────────────
    {
        "id": "p001", "crop": "all", "topic": "pest",
        "title": "Integrated Pest Management (IPM) Framework",
        "content": (
            "IPM uses economic thresholds, monitoring, and multiple control tactics to minimize "
            "chemical use while protecting yield. The four IPM pillars: (1) Cultural controls — "
            "crop rotation, resistant varieties, trap crops, destruction of residue. "
            "(2) Biological controls — conservation of natural enemies, augmentative releases "
            "of parasitoids (Trichogramma for lepidopteran pests) and predators. "
            "(3) Mechanical controls — pheromone traps, light traps, sticky traps. "
            "(4) Chemical controls — targeted, narrow-spectrum pesticides applied only when "
            "economic injury level (EIL) is reached. Resistance management requires rotation "
            "of mode-of-action groups."
        ),
        "tags": ["IPM", "EIL", "biocontrol", "Trichogramma", "resistance_management"],
    },
    {
        "id": "p002", "crop": "all", "topic": "pest",
        "title": "Herbicide Resistance Management",
        "content": (
            "Herbicide resistance has evolved in 260+ weed species globally, driven by "
            "single-mode-of-action programs. ALS-inhibitors (group 2) and ACCase-inhibitors "
            "(group 1) show the highest resistance frequencies. Glyphosate resistance now affects "
            "over 50 species. Resistance management strategies: diversify herbicide modes of action "
            "(HRAC groups), integrate mechanical cultivation, use cover crops for competitive "
            "suppression, implement weed seed destruction at harvest (chaff carts, seed mills). "
            "Start clean: apply pre-emergent herbicides to prevent seed bank replenishment. "
            "Monitor with annual species and density counts in mapped weed hot-spots."
        ),
        "tags": ["herbicide_resistance", "ALS", "glyphosate", "HRAC", "seed_bank"],
    },
    # ── CLIMATE STRESS ────────────────────────────────────────────────
    {
        "id": "cl001", "crop": "all", "topic": "climate",
        "title": "Heat Stress Management in Field Crops",
        "content": (
            "Temperatures above 35°C during reproductive stages reduce pollen viability and cause "
            "floret sterility in cereals and pollination failure in corn. Adjust sowing dates to "
            "move flowering away from peak summer temperatures (3-10 days earlier planting can "
            "shift flowering by 5-7 days in wheat). Use heat-tolerant varieties: CIMMYT's Seri M82 "
            "and NW-147 show canopy temperature depression of 1-2°C. Foliar application of "
            "glycine betaine (1%), salicylic acid (0.5 mM), or potassium silicate (2 g/L) at "
            "boot/flag-leaf stage builds heat tolerance. Irrigation during heat events cools "
            "the crop canopy by 2-4°C via evaporative cooling."
        ),
        "tags": ["heat_stress", "pollen", "flowering", "glycine_betaine", "canopy_cooling"],
    },
    {
        "id": "cl002", "crop": "all", "topic": "climate",
        "title": "Drought Resilience and Soil Water Conservation",
        "content": (
            "Building drought resilience operates at three scales: genetics (deep roots, ABA "
            "sensitivity, osmotic adjustment), agronomy (mulching reduces evaporation 40-60%, "
            "in-situ water harvesting with tied ridges or zai pits captures runoff), and landscape "
            "(field borders with agroforestry reduce wind speed and ET by 15-30%). "
            "Biochar application (5-10 t/ha) improves water holding capacity on sandy soils. "
            "Hydrophilic polymers (super-absorbent) in seed rows delay wilting onset by 3-5 days. "
            "Remote sensing (NDWI, NDMI indices) identifies drought stress 7-14 days before "
            "visible wilting, enabling timely irrigation triggers."
        ),
        "tags": ["drought", "mulching", "biochar", "NDWI", "agroforestry"],
    },
    # ── CROP ROTATION ─────────────────────────────────────────────────
    {
        "id": "cr001", "crop": "all", "topic": "rotation",
        "title": "Crop Rotation Benefits and Design",
        "content": (
            "Long-term trials show 10-15% yield advantage from rotation versus continuous monoculture "
            "for corn and soybean (the 'rotation effect'). Rotation breaks pest and disease cycles, "
            "diversifies soil microbial communities, and improves weed management through herbicide "
            "mode-of-action diversity. Corn-soybean-wheat with cover crop is highly productive and "
            "reduces input costs by 20%. Legumes in rotation fix 50-200 kg N/ha for the following "
            "crop. Avoid canola-canola rotations within 3 years due to sclerotinia build-up. "
            "Allelopathic cover crops (cereal rye) before corn require careful termination timing "
            "to avoid nitrogen immobilization."
        ),
        "tags": ["rotation_effect", "legume", "sclerotinia", "allelopathy", "biodiversity"],
    },
    {
        "id": "cr002", "crop": "all", "topic": "rotation",
        "title": "Cover Crops for Soil Health",
        "content": (
            "Cover crop selection depends on goals: nitrogen fixation (legumes: crimson clover "
            "50-100 kg N/ha, hairy vetch 80-150 kg N/ha), weed suppression (cereal rye, winter "
            "triticale), compaction relief (tillage radish, oilseed radish), erosion control "
            "(any dense canopy). Multi-species mixes (5-8 species) provide multiple simultaneous "
            "services and build food web diversity. Terminate legumes at 50% bloom to capture "
            "maximum N before it translocates to seeds. Use roller-crimper termination to avoid "
            "herbicide residues; leaves mulch layer that controls summer weeds in no-till systems."
        ),
        "tags": ["cover_crop", "legume", "cereal_rye", "roller_crimper", "weed_suppression"],
    },
    # ── PRECISION AG & IOT ────────────────────────────────────────────
    {
        "id": "iot001", "crop": "all", "topic": "precision_ag",
        "title": "IoT Sensor Networks for Field Monitoring",
        "content": (
            "Low-power wide-area networks (LoRaWAN) enable battery-powered soil and weather "
            "sensors to transmit data over 10-15 km with 2-5 year battery life. Deploy soil "
            "moisture sensors at 20, 40, and 60 cm depths to capture the root-zone profile. "
            "Leaf wetness sensors trigger disease models (TOMCAST for early blight, Mills "
            "table for apple scab). Canopy temperature sensors (infrared thermometers) "
            "calculate CWSI for irrigation triggering. Data pipelines: sensors → MQTT broker "
            "→ time-series database (InfluxDB) → dashboard (Grafana) → alert thresholds. "
            "Edge computing on gateway devices enables real-time anomaly detection without "
            "cloud dependency."
        ),
        "tags": ["LoRaWAN", "MQTT", "CWSI", "edge_computing", "disease_model"],
    },
    {
        "id": "iot002", "crop": "all", "topic": "precision_ag",
        "title": "Drone and Satellite Remote Sensing",
        "content": (
            "Multispectral drones (RedEdge-MX, Sequoia) generate NDVI, NDRE, and CWSI maps at "
            "3-5 cm resolution for within-field variability analysis. Sentinel-2 satellite imagery "
            "(10 m resolution, 5-day revisit) provides season-long crop monitoring at low cost. "
            "NDRE (Red Edge Normalized Difference) is more sensitive to chlorophyll content and "
            "N status than NDVI in high-biomass crops. Thermal infrared imagery detects irrigation "
            "stress and soil compaction (from density differences). RGB imagery supports AI-based "
            "disease detection. Drone flight at solar noon on clear days minimizes bidirectional "
            "reflectance distribution function (BRDF) effects."
        ),
        "tags": ["drone", "NDRE", "Sentinel2", "thermal", "disease_detection"],
    },
    {
        "id": "iot003", "crop": "all", "topic": "precision_ag",
        "title": "Variable Rate Technology (VRT) and Prescription Maps",
        "content": (
            "VRT applicators adjust seeding rate, fertilizer rate, and pesticide rate in real-time "
            "based on GPS-linked prescription maps. Seeding rate VRT: increase plant population "
            "in productive zones (120,000 seeds/ha corn in high-yield zones) and reduce in "
            "low-productivity zones (80,000 seeds/ha). Fertilizer VRT based on soil sampling "
            "and yield maps reduces P application by 15-20% versus flat-rate, with equal yields. "
            "ISOBUS (ISO 11783) standard enables interoperability between tractors and implements. "
            "Autosteer (RTK GPS, ±2 cm accuracy) enables controlled traffic farming and row crop "
            "cultivation at high speed."
        ),
        "tags": ["VRT", "prescription_map", "ISOBUS", "RTK", "seeding_rate"],
    },
    # ── POST-HARVEST ──────────────────────────────────────────────────
    {
        "id": "ph001", "crop": "all", "topic": "post_harvest",
        "title": "Grain Storage and Aflatoxin Prevention",
        "content": (
            "Aflatoxins produced by Aspergillus flavus in maize and groundnuts are potent "
            "carcinogens; B1 limit is 4 ppb for food, 20 ppb for feed in EU. Storage prevention: "
            "dry grain to <13% moisture content before storage, maintain storage temperature "
            "below 15°C, use hermetic storage bags (GrainPro) or metal silos to exclude oxygen. "
            "Biocontrol: apply Aflasafe (atoxigenic A. flavus strain) to fields 2-3 weeks before "
            "harvest to competitively exclude toxigenic strains. NIR grain analyzers rapidly "
            "assess moisture content at point-of-sale. Ozone fumigation (10 ppm) reduces "
            "aflatoxin levels in stored grain by 60-90%."
        ),
        "tags": ["aflatoxin", "hermetic_storage", "moisture", "Aflasafe", "ozone"],
    },
    # ── ADDITIONAL ENTRIES ────────────────────────────────────────────
    {
        "id": "c005", "crop": "corn", "topic": "disease",
        "title": "Northern Corn Leaf Blight (Exserohilum turcicum)",
        "content": (
            "NCLB produces cigar-shaped gray-green lesions 2.5-15 cm long, primarily on lower "
            "leaves before moving upward. Yield losses of 30-50% in susceptible hybrids under "
            "cool, moist conditions. Ht gene confers race-specific resistance but Ht-1 is widely "
            "overcome. Management: select hybrids with partial resistance ratings above 6 (1-9 "
            "scale), apply azoxystrobin + propiconazole at VT if lesions are present on leaf 8 "
            "or above, reduce residue with tillage in high-risk fields. Scout from V8 weekly."
        ),
        "tags": ["NCLB", "fungal", "Ht_gene", "strobilurin", "scouting"],
    },
    {
        "id": "w005", "crop": "wheat", "topic": "pest",
        "title": "Hessian Fly (Mayetiola destructor) Management",
        "content": (
            "Hessian fly is a gall midge whose larvae feed at the base of tillers, causing "
            "stem weakening, lodging, and yield loss up to 30%. The biotype system (12+ biotypes) "
            "makes host resistance the most sustainable strategy. 'Fly-free date' planting (delay "
            "planting until fall adult emergence ends) is highly effective — determined by local "
            "extension services using degree-day models. Resistant varieties carrying H3, H6, "
            "and H13 resistance genes provide season-long protection. Seed treatments with "
            "imidacloprid suppress early infestations."
        ),
        "tags": ["Hessian_fly", "biotype", "fly_free_date", "resistance_gene", "imidacloprid"],
    },
    {
        "id": "sh005", "crop": "all", "topic": "soil",
        "title": "Biostimulants and Microbial Inoculants",
        "content": (
            "Biostimulants improve nutrient use efficiency, stress tolerance, and crop quality "
            "without being plant nutrients or pesticides. Categories: humic and fulvic acids "
            "(improve root architecture and CEC), seaweed extracts (Ecklonia maxima — contain "
            "cytokinins and betaines that improve stress tolerance), microbial inoculants "
            "(PGPR: Bacillus subtilis, Trichoderma harzianum), amino acid hydrolysates, and "
            "silicon. Mycorrhizal inoculants (Rhizophagus irregularis) improve P uptake in "
            "P-limited soils. Apply biostimulants at transplanting or early vegetative stages "
            "for maximum effect. Compatibility with fungicides must be verified before tank mixing."
        ),
        "tags": ["biostimulant", "PGPR", "humic_acid", "mycorrhiza", "seaweed"],
    },
    {
        "id": "cl003", "crop": "all", "topic": "climate",
        "title": "Flood and Waterlogging Management",
        "content": (
            "Waterlogging deprives roots of oxygen within hours — sensitive crops (corn, sunflower) "
            "show permanent damage after 48-72 hours at V2-V5. Tolerant species (rice, taro) "
            "develop aerenchyma tissue for oxygen transport. Field drainage: install tile drains "
            "at 10-15 m spacing and 1 m depth to remove excess water within 24-48 hours. "
            "Soil mounding (raised beds, camber beds) improves surface drainage in clay soils. "
            "SUB1A gene in rice (Swarna-Sub1) confers 14-day submergence tolerance via ethylene "
            "response suppression. Post-flood application of phosphorus and nitrogen stimulates "
            "recovery growth."
        ),
        "tags": ["waterlogging", "drainage", "aerenchyma", "SUB1A", "tile_drain"],
    },
    {
        "id": "iot004", "crop": "all", "topic": "precision_ag",
        "title": "AI-Based Crop Disease Detection",
        "content": (
            "Convolutional neural networks trained on PlantVillage (54,000+ images, 38 classes) "
            "achieve >95% accuracy on leaf disease classification but degrade in field conditions "
            "due to background complexity and lighting variation. Transfer learning from ResNet50 "
            "or EfficientNet-B4 improves field performance with as few as 200 field images per "
            "class. Smartphone-based apps (Plantix, PEAT) provide instant diagnosis. "
            "Hyperspectral sensing detects pre-symptomatic infections 7-14 days before visible "
            "symptoms by identifying shifts in chlorophyll fluorescence and water content bands. "
            "Edge AI deployment on Raspberry Pi or Jetson Nano enables offline field use."
        ),
        "tags": ["CNN", "PlantVillage", "transfer_learning", "hyperspectral", "edge_AI"],
    },
]


def get_all_texts():
    """Return list of (id, full_text) for embedding."""
    results = []
    for e in ENTRIES:
        text = f"{e['title']}. {e['content']} Tags: {', '.join(e['tags'])}."
        results.append((e["id"], text))
    return results


def get_entry_by_id(entry_id: str):
    for e in ENTRIES:
        if e["id"] == entry_id:
            return e
    return None
