# Global variables
import math

print("SLAB DESIGN - INPUT SECTION")
print("=" * 60)

# ============================================================================
# 1. MATERIAL PROPERTIES
# ============================================================================

# Rebar strength selection
print("\nREBAR STRENGTH (Fy) N/mm²:")
print("1. 250 (Mild Steel)")
print("2. 410 (High Yield - Default)")
print("3. 460 (High Yield)")
choice = input("Choose (1/2/3, default=2): ").strip() or "2"

if choice == "1":
    rebar_strength = 250
elif choice == "3":
    rebar_strength = 460
else:
    rebar_strength = 410

print(f"✅ Selected: Fy = {rebar_strength} N/mm²")

# Concrete strength selection
print("\nCONCRETE STRENGTH (Fcu) N/mm²:")
print("1. 20 (C15/20)")
print("2. 25 (C20/25)")
print("3. 30 (C25/30 - Default)")
print("4. 37 (C30/37)")
print("5. 45 (C35/45)")
print("6. 50 (C40/50)")
choice = input("Choose (1-6, default=3): ").strip() or "3"

if choice == "1":
    concrete_strength = 20
elif choice == "2":
    concrete_strength = 25
elif choice == "4":
    concrete_strength = 37
elif choice == "5":
    concrete_strength = 45
elif choice == "6":
    concrete_strength = 50
else:
    concrete_strength = 30

print(f"✅ Selected: Fcu = {concrete_strength} N/mm²")

# ============================================================================
# 2. GEOMETRY
# ============================================================================

# Slab depth selection
print("\nSLAB DEPTH (mm):")
print("1. 150")
print("2. 200 (Default)")
print("3. 250")
print("4. 300")
print("5. 350")
print("6. 400")
choice = input("Choose (1-6, default=2): ").strip() or "2"

if choice == "1":
    slab_depth = 150
elif choice == "3":
    slab_depth = 250
elif choice == "4":
    slab_depth = 300
elif choice == "5":
    slab_depth = 350
elif choice == "6":
    slab_depth = 400
else:
    slab_depth = 200

print(f"✅ Selected: Slab depth = {slab_depth} mm")

# Rebar diameter selection
print("\nREBAR DIAMETER (mm):")
print("1. Y8")
print("2. Y10 (Default)")
print("3. Y12")
print("4. Y16")
print("5. Y20")
print("6. Y25")
print("7. Y32")
print("8. Y40")
choice = input("Choose (1-8, default=2): ").strip() or "2"

if choice == "1":
    rebar_diameter = 8
elif choice == "3":
    rebar_diameter = 12
elif choice == "4":
    rebar_diameter = 16
elif choice == "5":
    rebar_diameter = 20
elif choice == "6":
    rebar_diameter = 25
elif choice == "7":
    rebar_diameter = 32
elif choice == "8":
    rebar_diameter = 40
else:
    rebar_diameter = 10

print(f"✅ Selected: Y{rebar_diameter}")

# ============================================================================
# 3. EXPOSURE & COVER
# ============================================================================

print("\nCONCRETE COVER (Exposure Conditions):")
print("1. Mild Exposure - 25mm (Default)")
print("2. Moderate Exposure - 30mm")
print("3. Severe Exposure - 35mm")
print("4. Very Severe Exposure - 40mm")
print("5. Extreme Severe Exposure - 50mm")
choice = input("Choose (1-5, default=1): ").strip() or "1"

if choice == "2":
    concrete_cover = 30
elif choice == "3":
    concrete_cover = 35
elif choice == "4":
    concrete_cover = 40
elif choice == "5":
    concrete_cover = 50
else:
    concrete_cover = 25

print(f"✅ Selected: Cover = {concrete_cover} mm")

effective_depth = slab_depth - (concrete_cover + rebar_diameter / 2)

# Dead loads analysis
concrete_unit_weight = 24
slab_self_weight = concrete_unit_weight * slab_depth / 1000

plaster = 0.5
services = 0.5
finishes = 1.2
partition = 1
screeding = 0.5

Gk = slab_self_weight + plaster + screeding + partition + finishes + services

building_services = [
    {"building_purpose": "Commercial(Plaza,Shopping mall,Recreational centre)", "live_load": 2.5},
    {"building_purpose": "Residential", "live_load": 1.5},
    {"building_purpose": "Office", "live_load": 1.5},
    {"building_purpose": "Hotel or Hostel", "live_load": 4},
    {"building_purpose": "School(Class rooms)", "live_load": 3},
    {"building_purpose": "Libraries or Museum", "live_load": 4},
    {"building_purpose": "Mosque or Church", "live_load": 3},
    {"building_purpose": "Gymnasia,Studio,Concert halls", "live_load": 5},
    {"building_purpose": "Parking lot(for light weight vehicles)", "live_load": 2.5},
    {"building_purpose": "Plant rooms,boiler rooms,fan rooms", "live_load": 7.5},
]

print("\nBUILDING SERVICE TYPE:")
for i, service in enumerate(building_services):
    print(f"{i+1}. {service['building_purpose']}")

while True:
    try:
        choice = int(input("\nChoose a service type (1-10): "))
        if 1 <= choice <= len(building_services):
            break
        else:
            print("❌ Invalid choice. Please enter 1-10.")
    except ValueError:
        print("❌ Please enter a valid number.")

selected_service = building_services[choice - 1]
Qk = selected_service["live_load"]
print(f"✅ Selected: {selected_service['building_purpose']}")
print(f"Building live load = {Qk:.1f} kN/m²")

design_load = 1.4 * Gk + 1.6 * Qk
print(f"Design load = {design_load:.2f} kN/m²")

# Panel analysis
long_span = float(input('\nEnter panel longest span in mm: '))
short_span = float(input('Enter panel shortest span in mm: '))

lyLx = long_span / short_span
print(f"Ly/Lx = {lyLx:.2f}")

# ============================================================================
# DETERMINE IF ONE-WAY OR TWO-WAY SLAB
# ============================================================================

if lyLx > 2:
    print(f"\n{'='*60}")
    print(f"ONE-WAY SLAB DETECTED (Ly/Lx = {lyLx:.2f} > 2)")
    print(f"{'='*60}")
    
    slab_type = "one_way"
    
    span_effective = short_span / 1000
    max_moment = design_load * span_effective**2 / 8
    max_shear = design_load * span_effective / 2
    
    print(f"\n📐 ONE-WAY SLAB MOMENT CALCULATION:")
    print(f"   Span (Lx) = {span_effective:.3f} m")
    print(f"   Max moment = wL²/8 = {design_load:.2f} × {span_effective:.3f}² / 8 = {max_moment:.2f} kN·m/m")
    print(f"   Max shear = wL/2 = {design_load:.2f} × {span_effective:.3f} / 2 = {max_shear:.2f} kN/m")
    
    slab_boundary = "one_way"
    slab_condition = "simply supported"
    factor = 20
    beta_pos_short = 0.125
    beta_con_short = 0.5
    
else:
    print(f"\n{'='*60}")
    print(f"TWO-WAY SLAB DETECTED (Ly/Lx = {lyLx:.2f} ≤ 2)")
    print(f"{'='*60}")
    
    slab_type = "two_way"
    
    if abs(lyLx - 1.75) < 0.01:
        lyLx_rounded = 1.75
        print(f"   Ly/Lx = 1.75 detected - using exact value for coefficient lookup")
    else:
        lyLx_rounded = round(lyLx, 1)
        print(f"   Ly/Lx = {lyLx:.2f} rounded to {lyLx_rounded} for coefficient lookup")
    
    boundary_condition = [
        'interior panel',
        'one short edge discontinous',
        'one long edge discontinous',
        'two adjacent edges discontinous',
        'two short edges discontinous',
        'two long edges discontinous',
        'one long edge continous',
        'one short edge continous',
        'four edges discontinous'
    ]
    
    def display_menu_and_get_choice():
        print("\n=== PANEL TYPE SELECTION ===")
        for i, panel in enumerate(boundary_condition, 1):
            print(f"{i}. {panel}")
        
        while True:
            try:
                choice = int(input("\nChoose a panel type (1-9): "))
                if 1 <= choice <= len(boundary_condition):
                    selected_panel = boundary_condition[choice - 1]
                    print(f"Selected: {selected_panel}")
                    return selected_panel
                else:
                    print("❌ Invalid choice. Please enter 1-9.")
            except ValueError:
                print("❌ Please enter a valid number.")
    
    chosen_panel = display_menu_and_get_choice()
    print(f"\nNow performing calculations for: {chosen_panel}")
    
    if chosen_panel == "interior panel":
        slab_boundary = "interior"
    else:
        slab_boundary = "exterior"
    
    if chosen_panel == "four edges discontinous":
        slab_condition = "simply supported"
        factor = 20
    else:
        slab_condition = "continuous"
        factor = 26
    
    print(f"\n📋 Panel Type: {chosen_panel}")
    print(f"🏠 Slab Boundary: {slab_boundary}")
    print(f"📐 Deflection Condition: {slab_condition}")
    print(f"🔢 Deflection Factor: {factor}")

# ============================================================================
# MOMENT AND SHEAR COEFFICIENT TABLES
# ============================================================================

moment_coefficients = [
    {
        "panelType": "interior panel",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.031}, {"lyLx": 1.1, "value": 0.037}, {"lyLx": 1.2, "value": 0.042},
                {"lyLx": 1.3, "value": 0.046}, {"lyLx": 1.4, "value": 0.050}, {"lyLx": 1.5, "value": 0.053},
                {"lyLx": 1.75, "value": 0.059}, {"lyLx": 2.0, "value": 0.063}
            ]},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.024}, {"lyLx": 1.1, "value": 0.028}, {"lyLx": 1.2, "value": 0.032},
                {"lyLx": 1.3, "value": 0.035}, {"lyLx": 1.4, "value": 0.037}, {"lyLx": 1.5, "value": 0.040},
                {"lyLx": 1.75, "value": 0.044}, {"lyLx": 2.0, "value": 0.048}
            ]}
        ],
        "longSpanNegative": 0.032, "longSpanPositive": 0.024
    },
    {
        "panelType": "one short edge discontinous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.039}, {"lyLx": 1.1, "value": 0.044}, {"lyLx": 1.2, "value": 0.048},
                {"lyLx": 1.3, "value": 0.052}, {"lyLx": 1.4, "value": 0.055}, {"lyLx": 1.5, "value": 0.058},
                {"lyLx": 1.75, "value": 0.063}, {"lyLx": 2.0, "value": 0.067}
            ]},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.029}, {"lyLx": 1.1, "value": 0.033}, {"lyLx": 1.2, "value": 0.036},
                {"lyLx": 1.3, "value": 0.039}, {"lyLx": 1.4, "value": 0.041}, {"lyLx": 1.5, "value": 0.043},
                {"lyLx": 1.75, "value": 0.047}, {"lyLx": 2.0, "value": 0.050}
            ]}
        ],
        "longSpanNegative": 0.037, "longSpanPositive": 0.028
    },
    {
        "panelType": "one long edge discontinous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.039}, {"lyLx": 1.1, "value": 0.049}, {"lyLx": 1.2, "value": 0.056},
                {"lyLx": 1.3, "value": 0.062}, {"lyLx": 1.4, "value": 0.068}, {"lyLx": 1.5, "value": 0.073},
                {"lyLx": 1.75, "value": 0.082}, {"lyLx": 2.0, "value": 0.089}
            ]},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.030}, {"lyLx": 1.1, "value": 0.036}, {"lyLx": 1.2, "value": 0.042},
                {"lyLx": 1.3, "value": 0.047}, {"lyLx": 1.4, "value": 0.051}, {"lyLx": 1.5, "value": 0.055},
                {"lyLx": 1.75, "value": 0.062}, {"lyLx": 2.0, "value": 0.067}
            ]}
        ],
        "longSpanNegative": 0.037, "longSpanPositive": 0.028
    },
    {
        "panelType": "two adjacent edges discontinous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.047}, {"lyLx": 1.1, "value": 0.056}, {"lyLx": 1.2, "value": 0.063},
                {"lyLx": 1.3, "value": 0.069}, {"lyLx": 1.4, "value": 0.074}, {"lyLx": 1.5, "value": 0.078},
                {"lyLx": 1.75, "value": 0.087}, {"lyLx": 2.0, "value": 0.093}
            ]},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.036}, {"lyLx": 1.1, "value": 0.042}, {"lyLx": 1.2, "value": 0.047},
                {"lyLx": 1.3, "value": 0.051}, {"lyLx": 1.4, "value": 0.055}, {"lyLx": 1.5, "value": 0.059},
                {"lyLx": 1.75, "value": 0.065}, {"lyLx": 2.0, "value": 0.070}
            ]}
        ],
        "longSpanNegative": 0.045, "longSpanPositive": 0.034
    },
    {
        "panelType": "two short edges discontinous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.046}, {"lyLx": 1.1, "value": 0.050}, {"lyLx": 1.2, "value": 0.054},
                {"lyLx": 1.3, "value": 0.057}, {"lyLx": 1.4, "value": 0.060}, {"lyLx": 1.5, "value": 0.062},
                {"lyLx": 1.75, "value": 0.067}, {"lyLx": 2.0, "value": 0.070}
            ]},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.034}, {"lyLx": 1.1, "value": 0.038}, {"lyLx": 1.2, "value": 0.040},
                {"lyLx": 1.3, "value": 0.043}, {"lyLx": 1.4, "value": 0.045}, {"lyLx": 1.5, "value": 0.047},
                {"lyLx": 1.75, "value": 0.050}, {"lyLx": 2.0, "value": 0.053}
            ]}
        ],
        "longSpanNegative": None, "longSpanPositive": 0.034
    },
    {
        "panelType": "two long edges discontinous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": []},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.034}, {"lyLx": 1.1, "value": 0.046}, {"lyLx": 1.2, "value": 0.056},
                {"lyLx": 1.3, "value": 0.065}, {"lyLx": 1.4, "value": 0.072}, {"lyLx": 1.5, "value": 0.078},
                {"lyLx": 1.75, "value": 0.091}, {"lyLx": 2.0, "value": 0.100}
            ]}
        ],
        "longSpanNegative": 0.045, "longSpanPositive": 0.034
    },
    {
        "panelType": "one long edge continous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.057}, {"lyLx": 1.1, "value": 0.065}, {"lyLx": 1.2, "value": 0.071},
                {"lyLx": 1.3, "value": 0.076}, {"lyLx": 1.4, "value": 0.081}, {"lyLx": 1.5, "value": 0.084},
                {"lyLx": 1.75, "value": 0.092}, {"lyLx": 2.0, "value": 0.098}
            ]},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.043}, {"lyLx": 1.1, "value": 0.048}, {"lyLx": 1.2, "value": 0.053},
                {"lyLx": 1.3, "value": 0.057}, {"lyLx": 1.4, "value": 0.060}, {"lyLx": 1.5, "value": 0.063},
                {"lyLx": 1.75, "value": 0.069}, {"lyLx": 2.0, "value": 0.074}
            ]}
        ],
        "longSpanNegative": None, "longSpanPositive": 0.044
    },
    {
        "panelType": "one short edge continous",
        "shortSpan": [
            {"momentType": "Negative moment at continous edge", "coefficients": []},
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.042}, {"lyLx": 1.1, "value": 0.054}, {"lyLx": 1.2, "value": 0.063},
                {"lyLx": 1.3, "value": 0.071}, {"lyLx": 1.4, "value": 0.078}, {"lyLx": 1.5, "value": 0.084},
                {"lyLx": 1.75, "value": 0.096}, {"lyLx": 2.0, "value": 0.105}
            ]}
        ],
        "longSpanNegative": 0.058, "longSpanPositive": 0.044
    },
    {
        "panelType": "four edges discontinous",
        "shortSpan": [
            {"momentType": "Positive moment at mid-span", "coefficients": [
                {"lyLx": 1.0, "value": 0.055}, {"lyLx": 1.1, "value": 0.065}, {"lyLx": 1.2, "value": 0.074},
                {"lyLx": 1.3, "value": 0.081}, {"lyLx": 1.4, "value": 0.087}, {"lyLx": 1.5, "value": 0.092},
                {"lyLx": 1.75, "value": 0.103}, {"lyLx": 2.0, "value": 0.111}
            ]}
        ],
        "longSpanPositive": 0.056
    }
]

shear_coefficients = [
    {
        "panelType": "interior panel",
        "edges": [{"edgeType": "Continuous edge", "coefficients": [
            {"lyLx": 1.0, "value": 0.33}, {"lyLx": 1.1, "value": 0.36}, {"lyLx": 1.2, "value": 0.39},
            {"lyLx": 1.3, "value": 0.41}, {"lyLx": 1.4, "value": 0.43}, {"lyLx": 1.5, "value": 0.45},
            {"lyLx": 1.75, "value": 0.48}, {"lyLx": 2.0, "value": 0.50}
        ]}]
    },
    {
        "panelType": "one short edge discontinous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.36}, {"lyLx": 1.1, "value": 0.39}, {"lyLx": 1.2, "value": 0.42},
                {"lyLx": 1.3, "value": 0.44}, {"lyLx": 1.4, "value": 0.45}, {"lyLx": 1.5, "value": 0.47},
                {"lyLx": 1.75, "value": 0.50}, {"lyLx": 2.0, "value": 0.52}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}
            ]}
        ]
    },
    {
        "panelType": "one long edge discontinous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.36}, {"lyLx": 1.1, "value": 0.40}, {"lyLx": 1.2, "value": 0.44},
                {"lyLx": 1.3, "value": 0.47}, {"lyLx": 1.4, "value": 0.49}, {"lyLx": 1.5, "value": 0.51},
                {"lyLx": 1.75, "value": 0.55}, {"lyLx": 2.0, "value": 0.59}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.24}, {"lyLx": 1.1, "value": 0.27}, {"lyLx": 1.2, "value": 0.29},
                {"lyLx": 1.3, "value": 0.31}, {"lyLx": 1.4, "value": 0.32}, {"lyLx": 1.5, "value": 0.34},
                {"lyLx": 1.75, "value": 0.36}, {"lyLx": 2.0, "value": 0.38}
            ]}
        ]
    },
    {
        "panelType": "two adjacent edges discontinous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.40}, {"lyLx": 1.1, "value": 0.44}, {"lyLx": 1.2, "value": 0.47},
                {"lyLx": 1.3, "value": 0.50}, {"lyLx": 1.4, "value": 0.52}, {"lyLx": 1.5, "value": 0.54},
                {"lyLx": 1.75, "value": 0.57}, {"lyLx": 2.0, "value": 0.60}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.26}, {"lyLx": 1.1, "value": 0.29}, {"lyLx": 1.2, "value": 0.31},
                {"lyLx": 1.3, "value": 0.33}, {"lyLx": 1.4, "value": 0.34}, {"lyLx": 1.5, "value": 0.35},
                {"lyLx": 1.75, "value": 0.38}, {"lyLx": 2.0, "value": 0.40}
            ]}
        ]
    },
    {
        "panelType": "two short edges discontinous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.40}, {"lyLx": 1.1, "value": 0.43}, {"lyLx": 1.2, "value": 0.45},
                {"lyLx": 1.3, "value": 0.47}, {"lyLx": 1.4, "value": 0.48}, {"lyLx": 1.5, "value": 0.49},
                {"lyLx": 1.75, "value": 0.52}, {"lyLx": 2.0, "value": 0.54}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}
            ]}
        ]
    },
    {
        "panelType": "two long edges discontinous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.26}, {"lyLx": 1.1, "value": 0.30}, {"lyLx": 1.2, "value": 0.33},
                {"lyLx": 1.3, "value": 0.36}, {"lyLx": 1.4, "value": 0.38}, {"lyLx": 1.5, "value": 0.40},
                {"lyLx": 1.75, "value": 0.44}, {"lyLx": 2.0, "value": 0.47}
            ]}
        ]
    },
    {
        "panelType": "one long edge continous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.45}, {"lyLx": 1.1, "value": 0.48}, {"lyLx": 1.2, "value": 0.51},
                {"lyLx": 1.3, "value": 0.53}, {"lyLx": 1.4, "value": 0.55}, {"lyLx": 1.5, "value": 0.57},
                {"lyLx": 1.75, "value": 0.60}, {"lyLx": 2.0, "value": 0.63}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.30}, {"lyLx": 1.1, "value": 0.32}, {"lyLx": 1.2, "value": 0.34},
                {"lyLx": 1.3, "value": 0.35}, {"lyLx": 1.4, "value": 0.36}, {"lyLx": 1.5, "value": 0.37},
                {"lyLx": 1.75, "value": 0.39}, {"lyLx": 2.0, "value": 0.41}
            ]}
        ]
    },
    {
        "panelType": "one short edge continous",
        "edges": [
            {"edgeType": "Continuous edge", "coefficients": [
                {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}
            ]},
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.29}, {"lyLx": 1.1, "value": 0.33}, {"lyLx": 1.2, "value": 0.36},
                {"lyLx": 1.3, "value": 0.38}, {"lyLx": 1.4, "value": 0.40}, {"lyLx": 1.5, "value": 0.42},
                {"lyLx": 1.75, "value": 0.45}, {"lyLx": 2.0, "value": 0.48}
            ]}
        ]
    },
    {
        "panelType": "four edges discontinous",
        "edges": [
            {"edgeType": "Discontinuous edge", "coefficients": [
                {"lyLx": 1.0, "value": 0.33}, {"lyLx": 1.1, "value": 0.36}, {"lyLx": 1.2, "value": 0.39},
                {"lyLx": 1.3, "value": 0.41}, {"lyLx": 1.4, "value": 0.43}, {"lyLx": 1.5, "value": 0.45},
                {"lyLx": 1.75, "value": 0.48}, {"lyLx": 2.0, "value": 0.50}
            ]}
        ]
    }
]

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_min_steel_requirement():
    b = 1000
    if rebar_strength >= 410:
        min_ast_req = 0.13 * b * slab_depth / 100
    else:
        min_ast_req = 0.24 * b * slab_depth / 100
    return min_ast_req

def check_over_reinforcement(Ast_prov):
    b = 1000
    max_ast = 4 * b * slab_depth / 100
    return Ast_prov > max_ast, max_ast

def check_spacing_crack_control(spacing, effective_depth):
    max_allowed = min(3 * effective_depth, 750)
    return spacing <= max_allowed, max_allowed

def find_optimal_spacing(Ast_req, diameter):
    area_one_bar = math.pi * (diameter ** 2) / 4
    max_spacing = int((3 * effective_depth) // 25 * 25)
    max_spacing = min(max_spacing, 750)
    
    for spacing in range(max_spacing, 49, -25):
        Ast_prov = (area_one_bar * 1000) / spacing
        if Ast_prov >= Ast_req:
            excess_percent = ((Ast_prov - Ast_req) / Ast_req) * 100
            return spacing, Ast_prov, excess_percent
    
    spacing = max_spacing
    Ast_prov = (area_one_bar * 1000) / spacing
    excess_percent = ((Ast_prov - Ast_req) / Ast_req) * 100
    return spacing, Ast_prov, excess_percent

def design_reinforcement(applied_moment, span_location):
    min_ast_req = get_min_steel_requirement()
    
    if applied_moment is None or applied_moment == 0:
        print(f"\n⚠️ No moment provided for {span_location} - using minimum steel")
        print(f"   Minimum steel required = {min_ast_req:.2f} mm²")
        
        area_one_bar = math.pi * (rebar_diameter ** 2) / 4
        max_spacing = int(min((3 * effective_depth) // 25 * 25, 750))
        
        for spacing in range(max_spacing, 49, -25):
            Ast_prov = (area_one_bar * 1000) / spacing
            if Ast_prov >= min_ast_req:
                print(f"   ✅ PROVIDE MINIMUM STEEL: Y{rebar_diameter} @ {spacing} c/c")
                print(f"      Ast_prov = {Ast_prov:.2f} mm² (≥ {min_ast_req:.2f} mm²)")
                return min_ast_req, Ast_prov, spacing, True, 0  # k = 0 for minimum steel
        
        print(f"   ✅ PROVIDE MINIMUM STEEL: Y{rebar_diameter} @ 50 c/c")
        Ast_prov = (area_one_bar * 1000) / 50
        return min_ast_req, Ast_prov, 50, True, 0  # k = 0 for minimum steel
    
    k = (applied_moment * 10**6) / (1000 * concrete_strength * effective_depth**2)
    print(f"\n🔧 {span_location}:")
    print(f"   Moment = {applied_moment:.2f} kN·m")
    print(f"   k = {k:.4f}")
    
    lever_arm_factor = 0.5 + (0.25 - k / 0.9)**0.5
    Lf = min(lever_arm_factor, 0.95)
    lever_arm = Lf * effective_depth
    
    Ast_req = applied_moment * 10**6 / (0.95 * rebar_strength * lever_arm)
    print(f"   Ast_req = {Ast_req:.2f} mm²")
    
    spacing, Ast_prov, excess_percent = find_optimal_spacing(Ast_req, rebar_diameter)
    
    if Ast_prov >= min_ast_req:
        print(f"   ✅ PROVIDE: Y{rebar_diameter} @ {spacing} c/c")
        print(f"      Ast_prov = {Ast_prov:.2f} mm² ({excess_percent:.1f}% excess)")
        print(f"      ✅ Ast_prov ≥ Min Ast ({min_ast_req:.2f} mm²)")
        return Ast_req, Ast_prov, spacing, True, k  # Return k value
    else:
        # Adjust to minimum steel
        area_one_bar = math.pi * (rebar_diameter ** 2) / 4
        spacing = int((area_one_bar * 1000) / min_ast_req)
        spacing = int((spacing // 25) * 25)
        Ast_prov = (area_one_bar * 1000) / spacing
        print(f"   ⚠️ Ast_prov < Min Ast - adjusting to minimum steel")
        print(f"   ✅ PROVIDE: Y{rebar_diameter} @ {spacing} c/c")
        print(f"      Ast_prov = {Ast_prov:.2f} mm² (≥ {min_ast_req:.2f} mm²)")
        return Ast_req, Ast_prov, spacing, True, k  # Return k value

def check_shear_forces(beta_shear, design_load, span_length, effective_depth, concrete_strength, Ast_prov):
    print(f"\n🔪 SHEAR CHECK:")
    
    if beta_shear is None:
        beta_shear = 0.5
    
    Vsx = beta_shear * design_load * span_length / 1000
    print(f"   Applied shear (Vsx) = {Vsx:.2f} kN/m")
    
    v = (Vsx * 1000) / (1000 * effective_depth)
    print(f"   Shear stress (v) = {v:.3f} N/mm²")
    
    Vu = 0.8 * math.sqrt(concrete_strength)
    print(f"   Ultimate shear resistance (Vu) = {Vu:.3f} N/mm²")
    
    if v < Vu:
        print(f"   ✅ PASS: v < Vu")
        shear_ok = True
    else:
        print(f"   ❌ FAIL: v ≥ Vu")
        shear_ok = False
    
    if Ast_prov:
        ast_ratio = (100 * Ast_prov) / (1000 * effective_depth)
        ast_ratio = max(ast_ratio, 0.15)
        
        term1 = math.pow(ast_ratio, 1/3)
        term2 = math.pow(400 / effective_depth, 1/4) if effective_depth > 0 else 1.0
        term3 = math.pow(concrete_strength / 25, 1/3)
        
        Vc = (0.79 * term1 * term2 * term3) / 1.25
        print(f"   Design shear stress (Vc) = {Vc:.3f} N/mm²")
        
        if v < Vc:
            print(f"   ✅ PASS: v < Vc - no shear reinforcement needed")
        else:
            print(f"   ❌ FAIL: v ≥ Vc - shear reinforcement required")
    
    return shear_ok

def check_deflection_unified(Lx, effective_depth, Ast_req, Ast_prov, k_value, factor):
    """
    Unified deflection check for both one-way and two-way slabs
    k_value = M × 10⁶ / (b × d² × fcu) from moment calculation
    """
    print(f"\n📐 DEFLECTION CHECK:")
    
    Fs = (2/3) * (Ast_req / Ast_prov) * rebar_strength
    print(f"   Fs = {Fs:.2f} N/mm²")
    
    # Use k × fcu for M/bd²
    M_bd2 = k_value * concrete_strength
    print(f"   M/bd² = {M_bd2:.3f} N/mm²")
    
    Mf_numerator = 477 - Fs
    Mf_denominator = 120 * (0.9 + M_bd2)
    Mf = 0.55 + (Mf_numerator / Mf_denominator)
    Mf = min(Mf, 2.0)
    print(f"   Modification Factor (Mf) = {Mf:.2f}")
    
    allowable_ratio = Mf * factor
    actual_ratio = Lx / effective_depth
    
    print(f"   Actual (Lx/d) = {actual_ratio:.2f}")
    print(f"   Allowable (Lx/d) = {allowable_ratio:.2f}")
    
    if actual_ratio <= allowable_ratio:
        print(f"   ✅ PASS")
        return True
    else:
        print(f"   ❌ FAIL")
        return False

def extract_coefficients():
    if slab_type == "one_way":
        return 0.125, 0.5, None, None, None
    
    beta_neg_short = beta_pos_short = beta_neg_long = beta_pos_long = beta_con_short = None
    
    for panel in moment_coefficients:
        if panel["panelType"].lower() == chosen_panel.lower():
            if "shortSpan" in panel:
                for moment_data in panel["shortSpan"]:
                    for coeff in moment_data.get("coefficients", []):
                        if coeff["lyLx"] == lyLx_rounded and coeff["value"] is not None:
                            if "Negative" in moment_data["momentType"]:
                                beta_neg_short = coeff["value"]
                            elif "Positive" in moment_data["momentType"]:
                                beta_pos_short = coeff["value"]
            
            if "longSpanNegative" in panel and panel["longSpanNegative"] is not None:
                beta_neg_long = panel["longSpanNegative"]
            if "longSpanPositive" in panel and panel["longSpanPositive"] is not None:
                beta_pos_long = panel["longSpanPositive"]
            break
    
    for shear_panel in shear_coefficients:
        if shear_panel["panelType"].lower() == chosen_panel.lower():
            for edge_data in shear_panel.get("edges", []):
                for coeff in edge_data.get("coefficients", []):
                    if coeff["lyLx"] == lyLx_rounded and coeff["value"] is not None:
                        if "Continuous" in edge_data["edgeType"]:
                            beta_con_short = coeff["value"]
            break
    
    return beta_pos_short, beta_con_short, beta_neg_short, beta_neg_long, beta_pos_long

# ============================================================================
# TORSIONAL REINFORCEMENT FUNCTION
# ============================================================================

def calculate_torsional_rebar_unified(slab_type, slab_boundary, Ast_req_short):
    min_ast_req = get_min_steel_requirement()
    area_one_bar = math.pi * (rebar_diameter ** 2) / 4
    max_spacing = int(min((3 * effective_depth) // 25 * 25, 750))
    torsional_results = {}
    
    # Determine if torsional reinforcement is needed
    need_torsional = False
    
    if slab_type == "one_way":
        need_torsional = True
        print(f"\n🔗 TORSIONAL REINFORCEMENT (One-Way Slab):")
        print(f"   Simply supported slab - Torsional reinforcement required at supports")
    elif slab_type == "two_way" and slab_boundary == "exterior":
        need_torsional = True
        print(f"\n🔗 TORSIONAL REINFORCEMENT (Two-Way Slab):")
        print(f"   Exterior slab - Torsional reinforcement required at discontinuous corners")
    else:
        print(f"\n🔗 TORSIONAL REINFORCEMENT:")
        print(f"   Interior slab - No torsional reinforcement required")
        return None
    
    if need_torsional:
        # Short span torsional reinforcement
        Ast_torsional = 0.75 * Ast_req_short
        print(f"\n   Short Span Torsional Reinforcement (Top):")
        print(f"   Ast required = 0.75 × {Ast_req_short:.2f} = {Ast_torsional:.2f} mm²")
        
        # Check if Ast_torsional meets minimum steel
        if Ast_torsional < min_ast_req:
            print(f"   ⚠️ Ast required < Min Ast ({min_ast_req:.2f} mm²) - using Min Ast")
            Ast_torsional = min_ast_req
        
        # Find spacing for torsional reinforcement
        torsional_spacing = None
        for spacing in range(max_spacing, 49, -25):
            Ast_prov = (area_one_bar * 1000) / spacing
            if Ast_prov >= Ast_torsional:
                torsional_spacing = spacing
                break
        
        if torsional_spacing:
            Ast_prov = (area_one_bar * 1000) / torsional_spacing
            print(f"   ✅ PROVIDE: Y{rebar_diameter} @ {torsional_spacing} c/c at short span top")
            print(f"      Ast_prov = {Ast_prov:.2f} mm² (≥ {Ast_torsional:.2f} mm²)")
            torsional_results['short_span_top'] = {
                'Ast_req': Ast_torsional, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': torsional_spacing,
                'location': 'Top (Torsional)', 'span': 'Short Span'
            }
        else:
            print(f"   ⚠️ Using minimum spacing 50mm")
            Ast_prov = (area_one_bar * 1000) / 50
            torsional_results['short_span_top'] = {
                'Ast_req': Ast_torsional, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': 50,
                'location': 'Top (Torsional)', 'span': 'Short Span'
            }
        
        # Long span distribution reinforcement
        print(f"\n   Long Span Distribution Reinforcement (Top):")
        print(f"   Minimum steel required = {min_ast_req:.2f} mm²")
        
        dist_spacing = max_spacing
        for spacing in range(max_spacing, 49, -25):
            Ast_prov_dist = (area_one_bar * 1000) / spacing
            if Ast_prov_dist >= min_ast_req:
                dist_spacing = spacing
                break
        
        Ast_prov_dist = (area_one_bar * 1000) / dist_spacing
        print(f"   ✅ PROVIDE: Y{rebar_diameter} @ {dist_spacing} c/c at long span top (distribution)")
        print(f"      Ast_prov = {Ast_prov_dist:.2f} mm² (≥ {min_ast_req:.2f} mm²)")
        
        torsional_results['long_span_top'] = {
            'Ast_req': min_ast_req, 'Ast_prov': Ast_prov_dist,
            'diameter': rebar_diameter, 'spacing': dist_spacing,
            'location': 'Top (Distribution)', 'span': 'Long Span'
        }
    
    return torsional_results

# ============================================================================
# MAIN DESIGN EXECUTION
# ============================================================================

original_slab_depth = slab_depth
original_effective_depth = effective_depth

def perform_design():
    global slab_depth, effective_depth
    
    print(f"\n{'='*60}")
    print(f"DESIGN ITERATION")
    print(f"Slab Depth: {slab_depth}mm, Effective Depth: {effective_depth:.1f}mm")
    print(f"{'='*60}")
    
    design_results = {}
    torsional_results = {}
    deflection_ok = True
    shear_ok = True
    crack_control_ok = True
    
    # Helper function to get minimum steel spacing
    def get_min_steel_spacing():
        min_ast_req = get_min_steel_requirement()
        area_one_bar = math.pi * (rebar_diameter ** 2) / 4
        max_spacing = int(min((3 * effective_depth) // 25 * 25, 750))
        
        for spacing in range(max_spacing, 49, -25):
            Ast_prov = (area_one_bar * 1000) / spacing
            if Ast_prov >= min_ast_req:
                return spacing, Ast_prov, min_ast_req
        return 50, (area_one_bar * 1000) / 50, min_ast_req
    
    if slab_type == "one_way":
        # ============================================================
        # ONE-WAY SLAB DESIGN
        # ============================================================
        print(f"\n📐 ONE-WAY SLAB DESIGN:")
        
        span_effective = short_span / 1000
        max_moment = design_load * span_effective**2 / 8
        
        # Main Steel (Short Span Bottom)
        print(f"\n   Main Steel (Short Span Bottom):")
        Ast_req_short, Ast_prov_short, spacing_short, success, k_value = design_reinforcement(max_moment, "Main Steel - Short Span")
        
        design_results['short_bottom'] = {
            'Ast_req': Ast_req_short, 'Ast_prov': Ast_prov_short,
            'diameter': rebar_diameter, 'spacing': spacing_short,
            'moment': max_moment, 'location': 'Bottom', 'span': 'Short Span',
            'k_value': k_value
        }
        
        # Distribution Steel (Long Span Bottom) - FIXED: Proper minimum steel
        print(f"\n   Distribution Steel (Long Span Bottom):")
        spacing_long, Ast_prov_long, min_ast_req = get_min_steel_spacing()
        print(f"   ✅ PROVIDE MINIMUM STEEL: Y{rebar_diameter} @ {spacing_long} c/c")
        print(f"      Ast_prov = {Ast_prov_long:.2f} mm² (≥ {min_ast_req:.2f} mm²)")
        
        design_results['long_bottom'] = {
            'Ast_req': min_ast_req, 'Ast_prov': Ast_prov_long,
            'diameter': rebar_diameter, 'spacing': spacing_long,
            'moment': None, 'location': 'Bottom', 'span': 'Long Span'
        }
        
        # Deflection check
        deflection_ok = check_deflection_unified(short_span, effective_depth, 
                                                Ast_req_short, Ast_prov_short, 
                                                k_value, 20)
        
        # Shear check
        shear_ok = check_shear_forces(0.5, design_load, short_span, effective_depth, concrete_strength, Ast_prov_short)
        
        # Torsional reinforcement for one-way slab
        torsional_results = calculate_torsional_rebar_unified("one_way", None, Ast_req_short)
        
    else:
        # ============================================================
        # TWO-WAY SLAB DESIGN
        # ============================================================
        print(f"\n📐 TWO-WAY SLAB DESIGN:")
        print(f"   Ly/Lx used: {lyLx_rounded}")
        
        beta_pos_short, beta_con_short, beta_neg_short, beta_neg_long, beta_pos_long = extract_coefficients()
        
        # Short Span - Bottom (Positive)
        if beta_pos_short is not None:
            moment = beta_pos_short * design_load * (short_span / 1000)**2
            Ast_req, Ast_prov, spacing, success, k_value = design_reinforcement(moment, "Short Span - Positive (Bottom)")
            design_results['short_bottom'] = {
                'Ast_req': Ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': moment, 'location': 'Bottom', 'span': 'Short Span',
                'k_value': k_value
            }
        else:
            spacing, Ast_prov, min_ast_req = get_min_steel_spacing()
            design_results['short_bottom'] = {
                'Ast_req': min_ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': None, 'location': 'Bottom', 'span': 'Short Span',
                'k_value': 0
            }
            print(f"\n   Short Span (Bottom) - USING MINIMUM STEEL: Y{rebar_diameter} @ {spacing} c/c")
        
        # Short Span - Top (Negative)
        if beta_neg_short is not None:
            moment = beta_neg_short * design_load * (short_span / 1000)**2
            Ast_req, Ast_prov, spacing, success, k_value = design_reinforcement(moment, "Short Span - Negative (Top)")
            design_results['short_top'] = {
                'Ast_req': Ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': moment, 'location': 'Top', 'span': 'Short Span',
                'k_value': k_value
            }
        else:
            spacing, Ast_prov, min_ast_req = get_min_steel_spacing()
            design_results['short_top'] = {
                'Ast_req': min_ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': None, 'location': 'Top', 'span': 'Short Span',
                'k_value': 0
            }
            print(f"\n   Short Span (Top) - USING MINIMUM STEEL: Y{rebar_diameter} @ {spacing} c/c")
        
        # Long Span - Bottom (Positive)
        if beta_pos_long is not None:
            moment = beta_pos_long * design_load * (short_span / 1000)**2
            Ast_req, Ast_prov, spacing, success, k_value = design_reinforcement(moment, "Long Span - Positive (Bottom)")
            design_results['long_bottom'] = {
                'Ast_req': Ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': moment, 'location': 'Bottom', 'span': 'Long Span',
                'k_value': k_value
            }
        else:
            spacing, Ast_prov, min_ast_req = get_min_steel_spacing()
            design_results['long_bottom'] = {
                'Ast_req': min_ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': None, 'location': 'Bottom', 'span': 'Long Span',
                'k_value': 0
            }
            print(f"\n   Long Span (Bottom) - USING MINIMUM STEEL: Y{rebar_diameter} @ {spacing} c/c")
        
        # Long Span - Top (Negative)
        if beta_neg_long is not None:
            moment = beta_neg_long * design_load * (short_span / 1000)**2
            Ast_req, Ast_prov, spacing, success, k_value = design_reinforcement(moment, "Long Span - Negative (Top)")
            design_results['long_top'] = {
                'Ast_req': Ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': moment, 'location': 'Top', 'span': 'Long Span',
                'k_value': k_value
            }
        else:
            spacing, Ast_prov, min_ast_req = get_min_steel_spacing()
            design_results['long_top'] = {
                'Ast_req': min_ast_req, 'Ast_prov': Ast_prov,
                'diameter': rebar_diameter, 'spacing': spacing,
                'moment': None, 'location': 'Top', 'span': 'Long Span',
                'k_value': 0
            }
            print(f"\n   Long Span (Top) - USING MINIMUM STEEL: Y{rebar_diameter} @ {spacing} c/c")
        
        # Get Ast_req for torsional reinforcement
        Ast_req_short = design_results['short_bottom']['Ast_req']
        
        # Deflection check
        deflection_ok = check_deflection_unified(short_span, effective_depth,
                                                design_results['short_bottom']['Ast_req'],
                                                design_results['short_bottom']['Ast_prov'],
                                                design_results['short_bottom']['k_value'], 
                                                factor)
        
        # Shear check
        Ast_prov_bottom = design_results['short_bottom']['Ast_prov']
        shear_ok = check_shear_forces(beta_con_short if beta_con_short else 0.5, design_load,
                                        short_span, effective_depth, concrete_strength, Ast_prov_bottom)
        
        # Torsional reinforcement for two-way slab
        torsional_results = calculate_torsional_rebar_unified("two_way", slab_boundary, Ast_req_short)
    
    # ============================================================
    # UNIFIED CRACK CONTROL CHECK
    # ============================================================
    
    print(f"\n🔍 CRACK CONTROL CHECK:")
    
    min_ast_req = get_min_steel_requirement()
    max_allowed_spacing = min(3 * effective_depth, 750)
    
    print(f"\n   Minimum Ast for crack control = {min_ast_req:.2f} mm²")
    print(f"   Maximum spacing allowed = {max_allowed_spacing:.0f} mm")
    
    all_spacings_ok = True
    all_min_ast_ok = True
    all_over_reinf_ok = True
    
    # Check main reinforcement
    for location, result in design_results.items():
        if result.get('spacing'):
            location_name = location.replace('_', ' ').title()
            print(f"\n   {location_name} (at {result['location']}, {result['span']}):")
            
            spacing_ok, _ = check_spacing_crack_control(result['spacing'], effective_depth)
            if spacing_ok:
                print(f"      ✅ Spacing: {result['spacing']}mm ≤ {max_allowed_spacing:.0f}mm")
            else:
                print(f"      ❌ Spacing: {result['spacing']}mm > {max_allowed_spacing:.0f}mm")
                all_spacings_ok = False
            
            is_over, max_ast = check_over_reinforcement(result['Ast_prov'])
            if is_over:
                print(f"      ❌ Ast_prov = {result['Ast_prov']:.2f} mm² > {max_ast:.2f} mm² (4% of section)")
                all_over_reinf_ok = False
            else:
                print(f"      ✅ Ast_prov = {result['Ast_prov']:.2f} mm² ≤ {max_ast:.2f} mm²")
            
            if result['Ast_prov'] >= min_ast_req:
                print(f"      ✅ Ast_prov ≥ Min Ast ({min_ast_req:.2f} mm²)")
            else:
                print(f"      ❌ Ast_prov < Min Ast ({min_ast_req:.2f} mm²)")
                all_min_ast_ok = False
    
    # Check torsional reinforcement
    if torsional_results:
        print(f"\n   🔗 TORSIONAL REINFORCEMENT:")
        for location, result in torsional_results.items():
            location_name = location.replace('_', ' ').title()
            print(f"\n   {location_name} (at {result['location']}, {result['span']}):")
            
            spacing_ok, _ = check_spacing_crack_control(result['spacing'], effective_depth)
            if spacing_ok:
                print(f"      ✅ Spacing: {result['spacing']}mm ≤ {max_allowed_spacing:.0f}mm")
            else:
                print(f"      ❌ Spacing: {result['spacing']}mm > {max_allowed_spacing:.0f}mm")
                all_spacings_ok = False
            
            is_over, max_ast = check_over_reinforcement(result['Ast_prov'])
            if is_over:
                print(f"      ❌ Ast_prov = {result['Ast_prov']:.2f} mm² > {max_ast:.2f} mm² (4% of section)")
                all_over_reinf_ok = False
            else:
                print(f"      ✅ Ast_prov = {result['Ast_prov']:.2f} mm² ≤ {max_ast:.2f} mm²")
            
            if result['Ast_prov'] >= min_ast_req:
                print(f"      ✅ Ast_prov ≥ Min Ast ({min_ast_req:.2f} mm²)")
            else:
                print(f"      ❌ Ast_prov < Min Ast ({min_ast_req:.2f} mm²)")
                all_min_ast_ok = False
    
    crack_control_ok = all_spacings_ok and all_min_ast_ok and all_over_reinf_ok
    
    if crack_control_ok:
        print(f"\n   ✅ ALL CRACK CONTROL REQUIREMENTS MET")
    else:
        print(f"\n   ⚠️ SOME CRACK CONTROL ISSUES:")
        if not all_spacings_ok:
            print(f"      - Reduce spacing or increase slab depth")
        if not all_min_ast_ok:
            print(f"      - Increase reinforcement to meet minimum steel")
        if not all_over_reinf_ok:
            print(f"      - Section is over-reinforced - increase slab depth")
    
    design_successful = deflection_ok and shear_ok and crack_control_ok
    
    return design_successful, deflection_ok, shear_ok, crack_control_ok, design_results, torsional_results

# ============================================================================
# AUTO-ITERATION LOOP
# ============================================================================

print("\n🚀 STARTING SLAB DESIGN...")

design_successful = False
max_iterations = 10
iteration = 1
max_slab_depth = 500

while iteration <= max_iterations and not design_successful:
    print(f"\n{'='*60}")
    print(f"ITERATION {iteration}")
    print(f"Current Slab Depth: {slab_depth}mm, Effective Depth: {effective_depth:.1f}mm")
    print(f"{'='*60}")
    
    design_successful, deflection_ok, shear_ok, crack_control_ok, design_results, torsional_results = perform_design()
    
    if not design_successful:
        if not deflection_ok and iteration < max_iterations:
            if slab_depth >= max_slab_depth:
                print(f"\n💥 MAXIMUM SLAB DEPTH REACHED: {max_slab_depth}mm")
                break
            
            print(f"\n🔄 DEFLECTION FAILURE - AUTO INCREASING SLAB DEPTH BY 25mm...")
            slab_depth += 25
            effective_depth = slab_depth - concrete_cover - rebar_diameter/2
            iteration += 1
        else:
            print(f"\n💥 DESIGN FAILED due to shear or crack control issues!")
            break
    else:
        print(f"\n🎉 DESIGN SUCCESSFUL!")
        break

# ============================================================================
# FINAL SUMMARY
# ============================================================================

print(f"\n{'='*60}")
print("FINAL DESIGN SUMMARY")
print(f"{'='*60}")

print(f"\n📐 SLAB CONFIGURATION:")
print(f"   Slab Type: {slab_type.upper().replace('_', '-')}")
print(f"   Final Slab Depth: {slab_depth:.0f} mm")
print(f"   Effective Depth: {effective_depth:.1f} mm")
print(f"   Cover: {concrete_cover} mm")
print(f"   Concrete Grade: fcu = {concrete_strength} N/mm²")
print(f"   Rebar Grade: fy = {rebar_strength} N/mm²")
print(f"   Design Load: {design_load:.2f} kN/m²")

print(f"\n🔧 MAIN REINFORCEMENT SUMMARY:")
for location, result in design_results.items():
    if result.get('spacing'):
        location_name = location.replace('_', ' ').title()
        if result.get('moment'):
            print(f"   {location_name} (at {result['location']}, {result['span']}): Y{result['diameter']} @ {result['spacing']} c/c")
            print(f"      Ast_prov = {result['Ast_prov']:.2f} mm² (M = {result['moment']:.2f} kN·m)")
        else:
            print(f"   {location_name} (at {result['location']}, {result['span']}): Y{result['diameter']} @ {result['spacing']} c/c (MINIMUM STEEL)")
            print(f"      Ast_prov = {result['Ast_prov']:.2f} mm²")

if torsional_results:
    print(f"\n🔗 TORSIONAL REINFORCEMENT SUMMARY:")
    for location, result in torsional_results.items():
        location_name = location.replace('_', ' ').title()
        print(f"   {location_name} (at {result['location']}, {result['span']}): Y{result['diameter']} @ {result['spacing']} c/c")
        print(f"      Ast_req = {result['Ast_req']:.2f} mm²")
        print(f"      Ast_prov = {result['Ast_prov']:.2f} mm²")

print(f"\n✅ CHECKS SUMMARY:")
print(f"   {'✅' if deflection_ok else '❌'} Deflection: {'PASS' if deflection_ok else 'FAIL'}")
print(f"   {'✅' if shear_ok else '❌'} Shear: {'PASS' if shear_ok else 'FAIL'}")
print(f"   {'✅' if crack_control_ok else '❌'} Crack Control: {'PASS' if crack_control_ok else 'FAIL'}")

if design_successful:
    print(f"\n🎉 DESIGN COMPLETED SUCCESSFULLY!")
    print(f"   Total Depth Increase: {slab_depth - original_slab_depth:.0f} mm")
    print(f"   Iterations: {iteration}")
else:
    print(f"\n💥 DESIGN FAILED after {iteration} iterations!")
    print(f"   Consider:")
    print(f"   - Increasing slab depth manually")
    print(f"   - Using higher concrete grade")
    print(f"   - Reducing span length")
    print(f"   - Increasing rebar diameter")