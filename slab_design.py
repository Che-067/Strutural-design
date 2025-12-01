
# Global varaiables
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
else:  # default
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
else:  # default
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
else:  # default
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
else:  # default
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
else:  # default
    concrete_cover = 25

print(f"✅ Selected: Cover = {concrete_cover} mm")

effective_depth = slab_depth - (concrete_cover + rebar_diameter / 2)

# Dead loads analysis
concrete_unit_weight = 24
slab_self_weight = concrete_unit_weight * slab_depth / 1000 # in kN/m^2

plaster = 0.5 # in kN/m^2
services = 0.5 # in kN/m^2
finishes = 1.2 # in kN/m^2
partition = 1 # in kN/m^2
screeding = 0.5 # in kN/m^2

# total dead loads
Gk = slab_self_weight + plaster + screeding + partition + finishes + services

building_services = [
{"building_purpose":"Commercial(Plaza,Shopping mall,Recreational centre)",
"live_load": 2.5},
{"building_purpose":"Residential",
"live_load": 1.5},
{"building_purpose":"Office",
"live_load": 1.5},
{"building_purpose":"Hotel or Hostel",
"live_load": 4},
{"building_purpose":"School(Class rooms)",
"live_load": 3},
{"building_purpose":"Libraries or Museum",
"live_load": 4},
{"building_purpose":"Mosque or Church",
"live_load": 3},
{"building_purpose":"Gymnasia,Studio,Concert halls",
"live_load": 5},
{"building_purpose":"Parking lot(for light weight vehicles)",
"live_load": 2.5},
{"building_purpose":"Plant rooms,boiler rooms,fan rooms",
"live_load": 7.5},
]

 # Display live load options
for i, service in enumerate(building_services):
        print(f"{i+1}. {service["building_purpose"]}")
    
    # Get user choice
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
print(f"✓ Selected: {selected_service["building_purpose"]}")
            
print(f"building live load equals: {Qk:.1f} kN/m^2")

design_load = 1.4 * Gk + 1.6 * Qk
print(f"Design load equals: {design_load:.2f} kN/m^2")

# panel analysis and boundary condition
long_span = float(input('Enter panel longest span in mm: '))
short_span = float(input('Enter panel shortest span in mm: '))

# FIXED: boundary_condition now matches panelType in your data exactly
boundary_condition = [
  'interior panel',  # Changed from 'interior panel'
  'one short edge discontinous',
  'one long edge discontinous',
  'two adjacent edges discontinous',
  'two short edges discontinous',
  'two long edges discontinous',
  'one long edge continous',
  'one short edge continous',
  'four edges discontinous']

lyLx = round(long_span / short_span, 1)  # Round to match data values

while lyLx > 2:
    print(f"span ratio equals {lyLx}. Hence, slab requires one-way analysis and design")
    long_span = float(input('Enter panel longest span in mm: '))
    short_span = float(input('Enter panel shortest span in mm: '))
    break
print(f"span ratio equals: {lyLx:.1f}. Hence, we are ready to dive into the two_way_slab design...")
def display_menu_and_get_choice():
    """Display available options and let user choose by number"""
    print("=== PANEL TYPE SELECTION ===")
    
    # Display options
    for i, panel in enumerate(boundary_condition, 1):
        print(f"{i}. {panel}")
    
    # Get user choice
    while True:
        try:
            choice = int(input("\nChoose a panel type (1-9): "))
            if 1 <= choice <= len(boundary_condition):
                selected_panel = boundary_condition[choice - 1]
                print(f"Selected: {selected_panel}")
                return selected_panel
            else:
                print("X Invalid choice. Please enter 1-9.")
        except ValueError:
            print("X Please enter a valid number.")

# Usage: Your coefficient extraction code here...
chosen_panel = display_menu_and_get_choice()
print(f"\nNow performing calculations for: {chosen_panel}")

if chosen_panel == "interior panels":
    slab_boundary = "interior"
else:
    slab_boundary = "exterior"

# 2. Set deflection condition and factor
if chosen_panel == "four edges discontinous":
    slab_condition = "simply supported"
    factor = 20
else:
    slab_condition = "continuous"
    factor = 26

# 3. Set if torsional rebar is needed
needs_torsional_rebar = (slab_boundary == "exterior")

# ============================================================================
# STEP 3: DISPLAY FINAL CONFIGURATION
# ============================================================================

print("\n" + "=" * 60)
print("SLAB CONFIGURATION SETTINGS")
print("=" * 60)
print(f"📋 Panel Type: {chosen_panel}")
print(f"🏠 Slab Boundary: {slab_boundary}")
print(f"📐 Deflection Condition: {slab_condition}")
print(f"🔢 Deflection Factor: {factor}")
print(f"🔗 Torsional Rebar Required: {'Yes' if needs_torsional_rebar else 'No'}")

# ============================================================================
# STEP 4: READY FOR DESIGN CALCULATIONS
# ============================================================================

print("\n" + "=" * 60)
print("READY FOR DESIGN CALCULATIONS")
print("=" * 60)
print("Proceeding with moment and shear calculations...")

# MOMENT COEFFICIENT TABLE - ONLY MOMENT COEFFICIENTS
moment_coefficients = [
  {
    "panelType": "interior panel",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.031}, {"lyLx": 1.1, "value": 0.037}, {"lyLx": 1.2, "value": 0.042},
          {"lyLx": 1.3, "value": 0.046}, {"lyLx": 1.4, "value": 0.050}, {"lyLx": 1.5, "value": 0.053},
          {"lyLx": 1.75, "value": 0.059}, {"lyLx": 2.0, "value": 0.063}
        ]
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.024}, {"lyLx": 1.1, "value": 0.028}, {"lyLx": 1.2, "value": 0.032},
          {"lyLx": 1.3, "value": 0.035}, {"lyLx": 1.4, "value": 0.037}, {"lyLx": 1.5, "value": 0.040},
          {"lyLx": 1.75, "value": 0.044}, {"lyLx": 2.0, "value": 0.048}
        ]
      }
    ],
    "longSpanNegative": 0.032, 
    "longSpanPositive": 0.024
  },
  {
    "panelType": "one short edge discontinous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.039}, {"lyLx": 1.1, "value": 0.044}, {"lyLx": 1.2, "value": 0.048},
          {"lyLx": 1.3, "value": 0.052}, {"lyLx": 1.4, "value": 0.055}, {"lyLx": 1.5, "value": 0.058},
          {"lyLx": 1.75, "value": 0.063}, {"lyLx": 2.0, "value": 0.067}
        ]
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.029}, {"lyLx": 1.1, "value": 0.033}, {"lyLx": 1.2, "value": 0.036},
          {"lyLx": 1.3, "value": 0.039}, {"lyLx": 1.4, "value": 0.041}, {"lyLx": 1.5, "value": 0.043},
          {"lyLx": 1.75, "value": 0.047}, {"lyLx": 2.0, "value": 0.050}
        ]
      }
    ],
    "longSpanNegative": 0.037,
    "longSpanPositive": 0.028
  },
  {
    "panelType": "one long edge discontinous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.039}, {"lyLx": 1.1, "value": 0.049}, {"lyLx": 1.2, "value": 0.056},
          {"lyLx": 1.3, "value": 0.062}, {"lyLx": 1.4, "value": 0.068}, {"lyLx": 1.5, "value": 0.073},
          {"lyLx": 1.75, "value": 0.082}, {"lyLx": 2.0, "value": 0.089}
        ]
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.030}, {"lyLx": 1.1, "value": 0.036}, {"lyLx": 1.2, "value": 0.042},
          {"lyLx": 1.3, "value": 0.047}, {"lyLx": 1.4, "value": 0.051}, {"lyLx": 1.5, "value": 0.055},
          {"lyLx": 1.75, "value": 0.062}, {"lyLx": 2.0, "value": 0.067}
        ]
      }
    ],
    "longSpanNegative": 0.037, 
    "longSpanPositive": 0.028
  },
  {
    "panelType": "two adjacent edges discontinous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.047}, {"lyLx": 1.1, "value": 0.056}, {"lyLx": 1.2, "value": 0.063},
          {"lyLx": 1.3, "value": 0.069}, {"lyLx": 1.4, "value": 0.074}, {"lyLx": 1.5, "value": 0.078},
          {"lyLx": 1.75, "value": 0.087}, {"lyLx": 2.0, "value": 0.093}
        ]
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.036}, {"lyLx": 1.1, "value": 0.042}, {"lyLx": 1.2, "value": 0.047},
          {"lyLx": 1.3, "value": 0.051}, {"lyLx": 1.4, "value": 0.055}, {"lyLx": 1.5, "value": 0.059},
          {"lyLx": 1.75, "value": 0.065}, {"lyLx": 2.0, "value": 0.070}
        ]
      }
    ],
    "longSpanNegative": 0.045,
    "longSpanPositive": 0.034
  },
  {
    "panelType": "two short edges discontinous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.046}, {"lyLx": 1.1, "value": 0.050}, {"lyLx": 1.2, "value": 0.054},
          {"lyLx": 1.3, "value": 0.057}, {"lyLx": 1.4, "value": 0.060}, {"lyLx": 1.5, "value": 0.062},
          {"lyLx": 1.75, "value": 0.067}, {"lyLx": 2.0, "value": 0.070}
        ]
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.034}, {"lyLx": 1.1, "value": 0.038}, {"lyLx": 1.2, "value": 0.040},
          {"lyLx": 1.3, "value": 0.043}, {"lyLx": 1.4, "value": 0.045}, {"lyLx": 1.5, "value": 0.047},
          {"lyLx": 1.75, "value": 0.050}, {"lyLx": 2.0, "value": 0.053}
        ]
      }
    ],
    "longSpanNegative": None,
    "longSpanPositive": 0.034
  },
  {
    "panelType": "two long edges discontinous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": []
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.034}, {"lyLx": 1.1, "value": 0.046}, {"lyLx": 1.2, "value": 0.056},
          {"lyLx": 1.3, "value": 0.065}, {"lyLx": 1.4, "value": 0.072}, {"lyLx": 1.5, "value": 0.078},
          {"lyLx": 1.75, "value": 0.091}, {"lyLx": 2.0, "value": 0.100}
        ]
      }
    ],
    "longSpanNegative": 0.045,
    "longSpanPositive": 0.034
  },
  {
    "panelType": "one long edge continous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.057}, {"lyLx": 1.1, "value": 0.065}, {"lyLx": 1.2, "value": 0.071},
          {"lyLx": 1.3, "value": 0.076}, {"lyLx": 1.4, "value": 0.081}, {"lyLx": 1.5, "value": 0.084},
          {"lyLx": 1.75, "value": 0.092}, {"lyLx": 2.0, "value": 0.098}
        ]
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.043}, {"lyLx": 1.1, "value": 0.048}, {"lyLx": 1.2, "value": 0.053},
          {"lyLx": 1.3, "value": 0.057}, {"lyLx": 1.4, "value": 0.060}, {"lyLx": 1.5, "value": 0.063},
          {"lyLx": 1.75, "value": 0.069}, {"lyLx": 2.0, "value": 0.074}
        ]
      }
    ],
    "longSpanNegative": None, 
    "longSpanPositive": 0.044
  },
  {
    "panelType": "one short edge continous",
    "shortSpan": [
      { 
        "momentType": "Negative moment at continous edge", 
        "coefficients": []
      },
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.042}, {"lyLx": 1.1, "value": 0.054}, {"lyLx": 1.2, "value": 0.063},
          {"lyLx": 1.3, "value": 0.071}, {"lyLx": 1.4, "value": 0.078}, {"lyLx": 1.5, "value": 0.084},
          {"lyLx": 1.75, "value": 0.096}, {"lyLx": 2.0, "value": 0.105}
        ]
      }
    ],
    "longSpanNegative": 0.058,
    "longSpanPositive": 0.044
  },
  {
    "panelType": "four edges discontinous",
    "shortSpan": [
      { 
        "momentType": "Positive moment at mid-span", 
        "coefficients": [
          {"lyLx": 1.0, "value": 0.055}, {"lyLx": 1.1, "value": 0.065}, {"lyLx": 1.2, "value": 0.074},
          {"lyLx": 1.3, "value": 0.081}, {"lyLx": 1.4, "value": 0.087}, {"lyLx": 1.5, "value": 0.092},
          {"lyLx": 1.75, "value": 0.103}, {"lyLx": 2.0, "value": 0.111}
        ]
      }
    ],
    "longSpanPositive": 0.056
  }
]

# SHEAR COEFFICIENT TABLE - SEPARATE TABLE
shear_coefficients = [
    {
        "panelType": "interior panel",
        "edges": [
            {
                "edgeType": "Continuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.33}, {"lyLx": 1.1, "value": 0.36}, {"lyLx": 1.2, "value": 0.39},
                    {"lyLx": 1.3, "value": 0.41}, {"lyLx": 1.4, "value": 0.43}, {"lyLx": 1.5, "value": 0.45},
                    {"lyLx": 1.75, "value": 0.48}, {"lyLx": 2.0, "value": 0.50}, {"lyLx": 1.0, "value": 0.33}
                ]
            }
        ]
    },
    {
        "panelType": "one short edge discontinous",
        "edges": [
            {
                "edgeType": "Continuous edge", 
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.36}, {"lyLx": 1.1, "value": 0.39}, {"lyLx": 1.2, "value": 0.42},
                    {"lyLx": 1.3, "value": 0.44}, {"lyLx": 1.4, "value": 0.45}, {"lyLx": 1.5, "value": 0.47},
                    {"lyLx": 1.75, "value": 0.50}, {"lyLx": 2.0, "value": 0.52}, {"lyLx": 1.0, "value": 0.36}
                ]
            },
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                    {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                    {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}, {"lyLx": 1.0, "value": 0.24}
                ]
            }
        ]
    },
    {
        "panelType": "one long edge discontinous", 
        "edges": [
            {
                "edgeType": "Continuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.36}, {"lyLx": 1.1, "value": 0.40}, {"lyLx": 1.2, "value": 0.44},
                    {"lyLx": 1.3, "value": 0.47}, {"lyLx": 1.4, "value": 0.49}, {"lyLx": 1.5, "value": 0.51},
                    {"lyLx": 1.75, "value": 0.55}, {"lyLx": 2.0, "value": 0.59}, {"lyLx": 1.0, "value": 0.36}
                ]
            },
            {
                "edgeType": "Discontinuous edge", 
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.24}, {"lyLx": 1.1, "value": 0.27}, {"lyLx": 1.2, "value": 0.29},
                    {"lyLx": 1.3, "value": 0.31}, {"lyLx": 1.4, "value": 0.32}, {"lyLx": 1.5, "value": 0.34},
                    {"lyLx": 1.75, "value": 0.36}, {"lyLx": 2.0, "value": 0.38}, {"lyLx": 1.0, "value": None}
                ]
            }
        ]
    },
    {
        "panelType": "two adjacent edges discontinous",
        "edges": [
            {
                "edgeType": "Continuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.40}, {"lyLx": 1.1, "value": 0.44}, {"lyLx": 1.2, "value": 0.47},
                    {"lyLx": 1.3, "value": 0.50}, {"lyLx": 1.4, "value": 0.52}, {"lyLx": 1.5, "value": 0.54},
                    {"lyLx": 1.75, "value": 0.57}, {"lyLx": 2.0, "value": 0.60}, {"lyLx": 1.0, "value": 0.40}
                ]
            },
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.26}, {"lyLx": 1.1, "value": 0.29}, {"lyLx": 1.2, "value": 0.31},
                    {"lyLx": 1.3, "value": 0.33}, {"lyLx": 1.4, "value": 0.34}, {"lyLx": 1.5, "value": 0.35},
                    {"lyLx": 1.75, "value": 0.38}, {"lyLx": 2.0, "value": 0.40}, {"lyLx": 1.0, "value": 0.26}
                ]
            }
        ]
    },
    {
        "panelType": "two short edges discontinous",
        "edges": [
            {
                "edgeType": "Continuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.40}, {"lyLx": 1.1, "value": 0.43}, {"lyLx": 1.2, "value": 0.45},
                    {"lyLx": 1.3, "value": 0.47}, {"lyLx": 1.4, "value": 0.48}, {"lyLx": 1.5, "value": 0.49},
                    {"lyLx": 1.75, "value": 0.52}, {"lyLx": 2.0, "value": 0.54}, {"lyLx": 1.0, "value": None}
                ]
            },
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                    {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                    {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}, {"lyLx": 1.0, "value": 0.26}
                ]
            }
        ]
    },
    {
        "panelType": "two long edges discontinous", 
        "edges": [
            {
                "edgeType": "Continuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                    {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                    {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}, {"lyLx": 1.0, "value": 0.40}
                ]
            },
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.26}, {"lyLx": 1.1, "value": 0.30}, {"lyLx": 1.2, "value": 0.33},
                    {"lyLx": 1.3, "value": 0.36}, {"lyLx": 1.4, "value": 0.38}, {"lyLx": 1.5, "value": 0.40},
                    {"lyLx": 1.75, "value": 0.44}, {"lyLx": 2.0, "value": 0.47}, {"lyLx": 1.0, "value": None}
                ]
            }
        ]
    },
    {
        "panelType": "one long edge discontinous",
        "edges": [
            {
                "edgeType": "Continuous edge", 
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.45}, {"lyLx": 1.1, "value": 0.48}, {"lyLx": 1.2, "value": 0.51},
                    {"lyLx": 1.3, "value": 0.53}, {"lyLx": 1.4, "value": 0.55}, {"lyLx": 1.5, "value": 0.57},
                    {"lyLx": 1.75, "value": 0.60}, {"lyLx": 2.0, "value": 0.63}, {"lyLx": 1.0, "value": None}
                ]
            },
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.30}, {"lyLx": 1.1, "value": 0.32}, {"lyLx": 1.2, "value": 0.34},
                    {"lyLx": 1.3, "value": 0.35}, {"lyLx": 1.4, "value": 0.36}, {"lyLx": 1.5, "value": 0.37},
                    {"lyLx": 1.75, "value": 0.39}, {"lyLx": 2.0, "value": 0.41}, {"lyLx": 1.0, "value": 0.29}
                ]
            }
        ]
    },
    {
        "panelType": "one short edge discontinous"
        "", 
        "edges": [
            {
                "edgeType": "Continuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": None}, {"lyLx": 1.1, "value": None}, {"lyLx": 1.2, "value": None},
                    {"lyLx": 1.3, "value": None}, {"lyLx": 1.4, "value": None}, {"lyLx": 1.5, "value": None},
                    {"lyLx": 1.75, "value": None}, {"lyLx": 2.0, "value": None}, {"lyLx": 1.0, "value": 0.45}
                ]
            },
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.29}, {"lyLx": 1.1, "value": 0.33}, {"lyLx": 1.2, "value": 0.36},
                    {"lyLx": 1.3, "value": 0.38}, {"lyLx": 1.4, "value": 0.40}, {"lyLx": 1.5, "value": 0.42},
                    {"lyLx": 1.75, "value": 0.45}, {"lyLx": 2.0, "value": 0.48}, {"lyLx": 1.0, "value": 0.30}
                ]
            }
        ]
    },
    {
        "panelType": "four edges discontinous",
        "edges": [
            {
                "edgeType": "Discontinuous edge",
                "coefficients": [
                    {"lyLx": 1.0, "value": 0.33}, {"lyLx": 1.1, "value": 0.36}, {"lyLx": 1.2, "value": 0.39},
                    {"lyLx": 1.3, "value": 0.41}, {"lyLx": 1.4, "value": 0.43}, {"lyLx": 1.5, "value": 0.45},
                    {"lyLx": 1.75, "value": 0.48}, {"lyLx": 2.0, "value": 0.50}, {"lyLx": 1.0, "value": 0.33}
                ]
            }
        ]
    }
]

def extract_coefficients():
    """Extract beta_negative and beta_positive coefficients for both short and long spans"""
    beta_negative_short = None
    beta_positive_short = None
    beta_negative_long = None
    beta_positive_long = None
    beta_continuous_short = None
    beta_discontinuous_short = None

    print(f"🔍 Searching for: {chosen_panel}")
    print(f"🔍 With Ly/Lx: {lyLx}")
    
    # Loop through all panels in moment_coefficients
    for panel in moment_coefficients:
        print(f"📊 Checking moment panel: {panel['panelType']}")
        
        # Check if this panel matches the chosen one (normalize comparison)
        if panel["panelType"].lower() == chosen_panel.lower():
            print(f"✅ Match found! Processing: {panel['panelType']}")
            
            # SHORT SPAN MOMENT COEFFICIENTS
            print(f"\n📏 SHORT SPAN MOMENT COEFFICIENTS:")
            if "shortSpan" in panel:
                for moment_data in panel["shortSpan"]:
                    if "momentType" in moment_data:
                        print(f"  📋 Moment type: {moment_data['momentType']}")
                        
                        # Loop through coefficients for each moment type
                        for coeff in moment_data.get("coefficients", []):
                            if coeff["lyLx"] == lyLx:
                                if "Negative" in moment_data["momentType"]:
                                    beta_negative_short = coeff["value"]
                                    print(f"  ✅ Found negative coefficient: {beta_negative_short}")
                                elif "Positive" in moment_data["momentType"]:
                                    beta_positive_short = coeff["value"]
                                    print(f"  ✅ Found positive coefficient: {beta_positive_short}")
            
            # LONG SPAN MOMENT COEFFICIENTS
            print(f"\n📏 LONG SPAN MOMENT COEFFICIENTS:")
            # Check for long span negative coefficient
            if "longSpanNegative" in panel and panel["longSpanNegative"] is not None:
                beta_negative_long = panel["longSpanNegative"]
                print(f"  ✅ Found long span negative coefficient: {beta_negative_long}")
            elif "longSpan" in panel and panel["longSpan"] is not None:
                beta_negative_long = panel["longSpan"]
                print(f"  ✅ Found long span coefficient: {beta_negative_long}")
            
            # Check for long span positive coefficient
            if "longSpanPositive" in panel and panel["longSpanPositive"] is not None:
                beta_positive_long = panel["longSpanPositive"]
                print(f"  ✅ Found long span positive coefficient: {beta_positive_long}")
            
            break  # Found the matching panel
    
    # Extract shear coefficients from separate table
    print(f"\n🔪 SHEAR COEFFICIENTS:")
    for shear_panel in shear_coefficients:
        print(f"📊 Checking shear panel: {shear_panel['panelType']}")
        
        if shear_panel["panelType"].lower() == chosen_panel.lower():
            print(f"✅ Shear match found! Processing: {shear_panel['panelType']}")
            
            if "edges" in shear_panel:
                for edge_data in shear_panel["edges"]:
                    if "edgeType" in edge_data:
                        print(f"  📋 Edge type: {edge_data['edgeType']}")
                        
                        for coeff in edge_data.get("coefficients", []):
                            if coeff["lyLx"] == lyLx:
                                if "Continuous" in edge_data["edgeType"]:
                                    beta_continuous_short = coeff["value"]
                                    print(f"  ✅ Found continuous edge coefficient: {beta_continuous_short}")
                                elif "Discontinuous" in edge_data["edgeType"]:
                                    beta_discontinuous_short = coeff["value"]
                                    print(f"  ✅ Found discontinuous edge coefficient: {beta_discontinuous_short}")
            break
    
    # Display final results
    print(f"\n🎯 EXTRACTION RESULTS:")
    print(f"   SHORT SPAN MOMENT COEFFICIENTS:")
    print(f"     Beta Negative (β-): {beta_negative_short}")
    print(f"     Beta Positive (β+): {beta_positive_short}")
    print(f"   LONG SPAN MOMENT COEFFICIENTS:")
    print(f"     Beta Negative (β-): {beta_negative_long}")
    print(f"     Beta Positive (β+): {beta_positive_long}")
    print(f"   SHORT SPAN SHEAR COEFFICIENTS:")
    print(f"     Beta continuous (β): {beta_continuous_short}")
    print(f"     Beta discontinuous (β): {beta_discontinuous_short}")
    
    return (beta_negative_short, beta_positive_short, 
            beta_negative_long, beta_positive_long,
            beta_continuous_short, beta_discontinuous_short)

# Call the function and store all results
beta_neg_short, beta_pos_short, beta_neg_long, beta_pos_long, beta_con_short, beta_dis_short = extract_coefficients()

shortSpan1 = 'short span top'
shortSpan2 = 'short span bottom'
longSpan1 = 'long span top'
longSpan2 = 'long span bottom'
import math

# Global variables to track original values
original_slab_depth = slab_depth
original_effective_depth = effective_depth

# Function to find optimal spacing for a given diameter
def find_optimal_spacing(Ast_req, diameter):
    # Calculate area of one bar
    area_one_bar = math.pi * (diameter ** 2) / 4
    
    # Calculate maximum allowable spacing (3 * effective_depth rounded down to nearest 25mm)
    max_spacing = (3 * effective_depth) // 25 * 25
    
    # Generate spacings from maximum spacing down to minimum (largest to smallest)
    min_spacing = 50  # Minimum practical spacing
    spacings = []
    spacing = max_spacing
    while spacing >= min_spacing:
        spacings.append(spacing)
        spacing -= 25
    
    # If no spacings generated (max_spacing < min_spacing), use min_spacing
    if not spacings:
        spacings = [min_spacing]
    
    # Find the LARGEST spacing that meets Ast_req
    optimal_solution = None
    
    for spacing in spacings:
        # Calculate Ast provided per meter width
        Ast_prov = (area_one_bar * 1000) / spacing
        
        # Check if Ast_prov >= Ast_req
        if Ast_prov >= Ast_req:
            excess_percent = ((Ast_prov - Ast_req) / Ast_req) * 100
            # Take the FIRST solution found (which will be the largest spacing)
            optimal_solution = (spacing, Ast_prov, excess_percent)
            break
    
    # If no solution found with current diameter, use maximum spacing anyway
    if optimal_solution is None:
        spacing = max_spacing
        Ast_prov = (area_one_bar * 1000) / spacing
        excess_percent = ((Ast_prov - Ast_req) / Ast_req) * 100
        optimal_solution = (spacing, Ast_prov, excess_percent)
    
    return optimal_solution

# Minimum Ast check function with automatic spacing adjustment
def check_min_ast(slab_depth, rebar_type, Ast_prov, span_location, current_spacing, rebar_diameter):
    b = 1000  # mm (per meter width)
    D = slab_depth
    
    if rebar_strength >= 410:  # High yield steel
        min_ast_req = 0.13 * b * D / 100
        rebar_type_name = "High Yield"
    else:  # Mild steel
        min_ast_req = 0.24 * b * D / 100
        rebar_type_name = "Mild Steel"
    
    print(f"\n📏 MINIMUM STEEL CHECK for {span_location}:")
    print(f"   Rebar type: {rebar_type_name} (fy = {rebar_strength} N/mm²)")
    print(f"   Min Ast required: {min_ast_req:.2f} mm²")
    print(f"   Ast provided: {Ast_prov:.2f} mm²")
    
    if Ast_prov >= min_ast_req:
        print(f"   ✅ PASS: Ast_prov ({Ast_prov:.2f}) ≥ Min Ast ({min_ast_req:.2f})")
        return True, current_spacing, Ast_prov
    else:
        print(f"   ❌ FAIL: Ast_prov ({Ast_prov:.2f}) < Min Ast ({min_ast_req:.2f})")
        print(f"   🔄 Reducing spacing to meet minimum steel requirement...")
        
        # Calculate area of one bar
        area_one_bar = math.pi * (rebar_diameter ** 2) / 4
        
        # Reduce spacing by 25mm increments until Min Ast is satisfied
        new_spacing = current_spacing - 25
        min_spacing = 50  # Minimum practical spacing
        
        while new_spacing >= min_spacing:
            new_ast_prov = (area_one_bar * 1000) / new_spacing
            
            if new_ast_prov >= min_ast_req:
                print(f"   ✅ NEW PROVIDE: Y{rebar_diameter} @ {new_spacing} c/c")
                print(f"      New Ast_prov = {new_ast_prov:.2f} mm² ≥ Min Ast ({min_ast_req:.2f})")
                return True, new_spacing, new_ast_prov
            
            new_spacing -= 25
        
        # If we reach here, no spacing satisfies Min Ast requirement
        print(f"   💥 CRITICAL: Cannot meet Min Ast even at minimum spacing (50mm)")
        print(f"      Consider using larger diameter bars")
        return False, current_spacing, Ast_prov

# Function to calculate torsional reinforcement
def calculate_torsional_rebar(Ast_prov_positive_short, slab_boundary, rebar_diameter):
    if slab_boundary == "interior":
        print(f"\n🏠 TORSIONAL REINFORCEMENT:")
        print(f"   Interior slab - No torsional reinforcement required")
        return None, None
    else:
        print(f"\n🔗 TORSIONAL REINFORCEMENT:")
        Ast_torsional = 0.75 * Ast_prov_positive_short
        print(f"   Ast required for torsional reinforcement: {Ast_torsional:.2f} mm²")
        
        # Find spacing for torsional rebar
        area_one_bar = math.pi * (rebar_diameter ** 2) / 4
        max_spacing = (3 * effective_depth) // 25 * 25
        
        # Find optimal spacing for torsional rebar
        spacings = []
        spacing = max_spacing
        while spacing >= 50:
            spacings.append(spacing)
            spacing -= 25
        
        optimal_spacing = None
        for spacing in spacings:
            Ast_prov_torsional = (area_one_bar * 1000) / spacing
            if Ast_prov_torsional >= Ast_torsional:
                optimal_spacing = spacing
                break
        
        if optimal_spacing:
            print(f"   ✅ PROVIDE: Y{rebar_diameter} @ {optimal_spacing} c/c for torsional reinforcement")
            print(f"      Ast_prov_torsional = {Ast_prov_torsional:.2f} mm²")
            return Ast_torsional, optimal_spacing
        else:
            print(f"   ❌ No suitable spacing found for torsional reinforcement")
            return Ast_torsional, None

# Deflection check function
def check_deflection(Lx, effective_depth, Ast_req, Ast_prov, k_positive_short, span_location, slab_condition):
    print(f"\n📐 DEFLECTION CHECK for {span_location}:")
    
    # Calculate Fs
    Fs = (2/3) * (Ast_req / Ast_prov) * rebar_strength
    print(f"   Fs = {Fs:.2f} N/mm²")
    
    # Calculate Modification factor
    Mf_numerator = 477 - Fs
    Mf_denominator = 120 * (0.9 + (k_positive_short * concrete_strength))
    Mf = 0.55 + (Mf_numerator / Mf_denominator)
    
    # Limit Mf to 2.0
    Mf = min(Mf, 2.0)
    print(f"   Modification Factor (Mf) = {Mf:.2f}")
    
    # Calculate allowable span/depth ratio
    allowable_ratio = Mf * factor
    actual_ratio = Lx / effective_depth
    
    print(f"   Actual (Lx/d) = {actual_ratio:.2f}")
    print(f"   Allowable (Lx/d) = {allowable_ratio:.2f}")
    
    if actual_ratio <= allowable_ratio:
        print(f"   ✅ PASS: {actual_ratio:.2f} ≤ {allowable_ratio:.2f}")
        return True, actual_ratio, allowable_ratio
    else:
        print(f"   ❌ FAIL: {actual_ratio:.2f} > {allowable_ratio:.2f}")
        print(f"   ⚠️  Increase slab depth or provide more reinforcement")
        return False, actual_ratio, allowable_ratio

# SHEAR CHECK FUNCTION - ADDED HERE
def check_shear(beta_con_short, design_load, short_span, effective_depth, concrete_strength, Ast_prov_bottom):
    """Check shear requirements according to your specifications"""
    print(f"\n🔪 SHEAR CHECK:")
    
    if beta_con_short is None:
        print("   ⚠️ No shear coefficient available - skipping shear check")
        return True, None, None, None
    
    # Calculate applied shear
    Vsx = beta_con_short * design_load * short_span / 1000  # kN/m
    print(f"   Applied shear force (Vsx) = {Vsx:.2f} kN/m")
    
    # Calculate shear stress
    v = (Vsx * 1000) / (1000 * effective_depth)  # N/mm²
    print(f"   Shear stress (v) = {v:.3f} N/mm²")
    
    # Calculate ultimate shear resistance
    Vu = 0.8 * math.sqrt(concrete_strength)  # N/mm²
    print(f"   Ultimate shear resistance (Vu) = {Vu:.3f} N/mm²")
    
    # Check if shear links required
    if v < Vu:
        print(f"   ✅ PASS: v ({v:.3f} N/mm²) < Vu ({Vu:.3f} N/mm²)")
        print(f"   No shear links required")
        shear_ok = True
    else:
        print(f"   ❌ FAIL: v ({v:.3f} N/mm²) ≥ Vu ({Vu:.3f} N/mm²)")
        print(f"   ⚠️ Shear links required or increase slab depth")
        shear_ok = False
    
    # Calculate shear stress at mid of panel
    if Ast_prov_bottom:
        shear_stress_mid = (100 * Ast_prov_bottom) / (1000 * effective_depth)
        print(f"\n   Shear stress at mid of panel = {shear_stress_mid:.3f}")
        
        # Calculate design shear stress (Vc)
        ast_ratio = (100 * Ast_prov_bottom) / (1000 * effective_depth)
        
        # Ensure ast_ratio is not too small
        if ast_ratio < 0.15:
            ast_ratio = 0.15  # Minimum as per code
            
        term1 = math.pow(ast_ratio, 1/3)
        term2 = math.pow(400 / effective_depth, 1/4) if effective_depth > 0 else 1.0
        term3 = math.pow(concrete_strength / 25, 1/3)
        
        Vc = (0.79 * term1 * term2 * term3) / 1.25
        print(f"   Design shear stress (Vc) = {Vc:.3f} N/mm²")
        
        if v < Vc:
            print(f"   ✅ PASS: v ({v:.3f} N/mm²) < Vc ({Vc:.3f} N/mm²)")
            print(f"   Shear reinforcements are not required")
            shear_detailed_ok = True
        else:
            print(f"   ❌ FAIL: v ({v:.3f} N/mm²) ≥ Vc ({Vc:.3f} N/mm²)")
            print(f"   Shear reinforcements required")
            shear_detailed_ok = False
    else:
        print(f"   ⚠️ No Ast provided for bottom reinforcement - skipping detailed shear check")
        shear_detailed_ok = True
    
    return shear_ok and shear_detailed_ok, v, Vu, Vc

# CRACK CONTROL CHECK FUNCTION - ADDED HERE
def check_crack_control(design_results, effective_depth, slab_depth, rebar_strength):
    """Check crack control requirements"""
    print(f"\n🔍 DETAILED CRACK CONTROL CHECK:")
    
    all_spacings_ok = True
    problem_spacings = []
    
    # Check spacing against 3 × effective_depth
    for location, result in design_results.items():
        if result['spacing']:
            spacing = result['spacing']
            max_allowed = 3 * effective_depth
            
            if spacing > max_allowed:
                all_spacings_ok = False
                problem_spacings.append((location, spacing, max_allowed))
                print(f"   ❌ {location.replace('_', ' ').title()}: Spacing {spacing}mm > {max_allowed:.0f}mm (3×d)")
            else:
                print(f"   ✅ {location.replace('_', ' ').title()}: Spacing {spacing}mm ≤ {max_allowed:.0f}mm (3×d)")
    
    # Check minimum steel for crack control
    print(f"\n📏 MINIMUM STEEL FOR CRACK CONTROL:")
    b = 1000  # mm width
    
    if rebar_strength >= 410:  # High yield steel
        min_ast_crack = 0.13 * b * slab_depth / 100
        rebar_type = "High Yield"
    else:  # Mild steel
        min_ast_crack = 0.24 * b * slab_depth / 100
        rebar_type = "Mild Steel"
    
    print(f"   Rebar type: {rebar_type} (fy = {rebar_strength} N/mm²)")
    print(f"   Minimum Ast for crack control = {min_ast_crack:.2f} mm²")
    
    all_min_ast_ok = True
    for location, result in design_results.items():
        if result['Ast_prov']:
            if result['Ast_prov'] >= min_ast_crack:
                print(f"   ✅ {location.replace('_', ' ').title()}: Ast_prov = {result['Ast_prov']:.2f} mm² ≥ {min_ast_crack:.2f} mm²")
            else:
                print(f"   ❌ {location.replace('_', ' ').title()}: Ast_prov = {result['Ast_prov']:.2f} mm² < {min_ast_crack:.2f} mm²")
                all_min_ast_ok = False
    
    crack_control_ok = all_spacings_ok and all_min_ast_ok
    
    if crack_control_ok:
        print(f"\n   ✅ ALL CRACK CONTROL REQUIREMENTS MET")
    else:
        print(f"\n   ⚠️ SOME CRACK CONTROL REQUIREMENTS NOT MET")
        if problem_spacings:
            print(f"   - Reduce spacing or increase slab depth")
        if not all_min_ast_ok:
            print(f"   - Increase reinforcement to meet minimum steel requirements")
    
    return crack_control_ok

# Rebar design function with steel provision check
def design_with_provision(k, applied_moment, span, slab_condition):
    lever_arm_factor = 0.5 + (0.25 - k / 0.9)**0.5
    Lf = min(lever_arm_factor, 0.95)
    
    lever_arm = Lf * effective_depth
    Ast_req = applied_moment * 10**6 / (0.95 * rebar_strength * lever_arm)
    
    print(f"Area of steel required at {span}: {Ast_req:.2f} mm²")
    
    # Find optimal spacing for the given trial diameter
    optimal_spacing = find_optimal_spacing(Ast_req, rebar_diameter)
    
    if optimal_spacing:
        spacing, Ast_prov, excess_percent = optimal_spacing
        
        # Over-reinforcement is NOT a failure, just a warning for optimization
        if excess_percent <= 15:
            print(f"  ✅ PROVIDE: Y{rebar_diameter} @ {spacing} c/c")
            print(f"     Ast_prov = {Ast_prov:.2f} mm² ({excess_percent:.1f}% excess)")
            steel_status = "optimal"
        else:
            print(f"  ✅ PROVIDE: Y{rebar_diameter} @ {spacing} c/c")
            print(f"     Ast_prov = {Ast_prov:.2f} mm² ({excess_percent:.1f}% excess - Ast provided morethan 15%")
            print(f"     💡 Suggestion: Consider increasing the rebar spacing for cost optimization, provided crack control limit is respected")
            steel_status = "possible over_reinforced section"
        
        # Perform minimum Ast check with automatic spacing adjustment
        min_ast_ok, final_spacing, final_ast_prov = check_min_ast(slab_depth, "high_yield", Ast_prov, span, spacing, rebar_diameter)
        
        # Update values if spacing was adjusted for minimum steel
        if final_spacing != spacing:
            spacing = final_spacing
            Ast_prov = final_ast_prov
            print(f"  🔄 UPDATED: Y{rebar_diameter} @ {spacing} c/c (for minimum steel)")
            print(f"     Final Ast_prov = {Ast_prov:.2f} mm²")
        
        return Ast_req, Ast_prov, spacing, min_ast_ok, steel_status
    else:
        print(f"  ❌ No suitable spacing found for Y{rebar_diameter} diameter, may be try other rebar diamters")
        return Ast_req, None, None, False, "failed"

# Main design execution with automatic adjustments
def perform_design():
    global slab_depth, effective_depth
    
    print(f"\n📐 MOMENT CALCULATIONS:")
    print(f"   Short Span Moments and Area of Steel Required:")

    # Store results for reporting
    design_results = {}
    min_ast_results = {}
    deflection_results = {}
    steel_status_results = {}

    # Calculate moments and reinforcement
    k_positive_short = None  # Store for deflection check
    Ast_prov_positive_short = None  # Store for torsional reinforcement

    if beta_neg_short is not None:
        short_top = beta_neg_short * design_load * (short_span / 1000)**2
        k1 = (short_top * 10**6) / (1000 * concrete_strength * effective_depth**2)
        print(f"\n     Negative Moment = {short_top:.2f} kN.m")
        Ast_req, Ast_prov, spacing, min_ast_ok, steel_status = design_with_provision(k1, short_top, shortSpan1, slab_condition)
        design_results['short_top'] = {'Ast_req': Ast_req, 'Ast_prov': Ast_prov, 'diameter': rebar_diameter, 'spacing': spacing}
        min_ast_results['short_top'] = min_ast_ok
        steel_status_results['short_top'] = steel_status

    if beta_pos_short is not None:
        short_bottom = beta_pos_short * design_load * (short_span / 1000)**2
        k2 = (short_bottom * 10**6) / (1000 * concrete_strength * effective_depth**2)
        k_positive_short = k2  # Store for deflection check
        print(f"\n     Positive Moment = {short_bottom:.2f} kN.m")
        Ast_req, Ast_prov, spacing, min_ast_ok, steel_status = design_with_provision(k2, short_bottom, shortSpan2, slab_condition)
        design_results['short_bottom'] = {'Ast_req': Ast_req, 'Ast_prov': Ast_prov, 'diameter': rebar_diameter, 'spacing': spacing}
        min_ast_results['short_bottom'] = min_ast_ok
        steel_status_results['short_bottom'] = steel_status
        Ast_prov_positive_short = Ast_prov  # Store for torsional reinforcement

    print(f"\n   Long Span Moments:")
    if beta_neg_long is not None:
        long_top = beta_neg_long * design_load * (short_span / 1000)**2
        k3 = (long_top * 10**6) / (1000 * concrete_strength * effective_depth**2)
        print(f"\n     Negative Moment = {long_top:.2f} kN.m")
        Ast_req, Ast_prov, spacing, min_ast_ok, steel_status = design_with_provision(k3, long_top, longSpan1, slab_condition)
        design_results['long_top'] = {'Ast_req': Ast_req, 'Ast_prov': Ast_prov, 'diameter': rebar_diameter, 'spacing': spacing}
        min_ast_results['long_top'] = min_ast_ok
        steel_status_results['long_top'] = steel_status

    if beta_pos_long is not None:
        long_bottom = beta_pos_long * design_load * (short_span / 1000)**2
        k4 = (long_bottom * 10**6) / (1000 * concrete_strength * effective_depth**2)
        print(f"\n     Positive Moment = {long_bottom:.2f} kN.m")
        Ast_req, Ast_prov, spacing, min_ast_ok, steel_status = design_with_provision(k4, long_bottom, longSpan2, slab_condition)
        design_results['long_bottom'] = {'Ast_req': Ast_req, 'Ast_prov': Ast_prov, 'diameter': rebar_diameter, 'spacing': spacing}
        min_ast_results['long_bottom'] = min_ast_ok
        steel_status_results['long_bottom'] = steel_status

    # Calculate torsional reinforcement
    if Ast_prov_positive_short is not None:
        Ast_torsional, torsional_spacing = calculate_torsional_rebar(Ast_prov_positive_short, slab_boundary, rebar_diameter)

    # Perform deflection check (using short span positive moment)
    deflection_ok = True
    actual_ratio = None
    allowable_ratio = None
    
    if k_positive_short is not None and 'short_bottom' in design_results:
        Ast_req_short = design_results['short_bottom']['Ast_req']
        Ast_prov_short = design_results['short_bottom']['Ast_prov']
        deflection_ok, actual_ratio, allowable_ratio = check_deflection(short_span, effective_depth, Ast_req_short, Ast_prov_short, 
                                       k_positive_short, "Short Span", slab_condition)
        deflection_results['short_span'] = deflection_ok

    # PERFORM SHEAR CHECK - ADDED HERE AS REQUESTED
    shear_ok = True
    v = None
    Vu = None
    Vc = None
    
    if 'short_bottom' in design_results:
        Ast_prov_bottom = design_results['short_bottom']['Ast_prov']
        shear_ok, v, Vu, Vc = check_shear(beta_con_short, design_load, short_span, effective_depth, concrete_strength, Ast_prov_bottom)
    
    # Perform crack control check
    crack_control_ok = check_crack_control(design_results, effective_depth, slab_depth, rebar_strength)

    # Final summary - OVER-REINFORCEMENT IS NOT A FAILURE
    print(f"\n🎯 DESIGN SUMMARY:")
    all_passed = True
    has_over_reinforcement = False

    for location, result in design_results.items():
        if result['Ast_prov']:
            excess_percent = ((result['Ast_prov'] - result['Ast_req']) / result['Ast_req']) * 100
            min_ast_ok = min_ast_results.get(location, False)
            steel_status = steel_status_results.get(location, "optimal")
            
            # Only minimum steel requirement is a real failure
            if min_ast_ok:
                if steel_status == "optimal":
                    status = "✅ PASS"
                else:  # over_reinforced
                    status = "✅ PASS (over-reinforced section, possibly due to crack control limit)"
                    has_over_reinforcement = True
            else:
                status = "❌ FAIL"
                all_passed = False
                
            print(f"   {status} {location.replace('_', ' ').title()}: Y{result['diameter']} @ {result['spacing']} c/c")
            
            if excess_percent > 15:
                print(f"      - Excess steel: {excess_percent:.1f}% ")
            if not min_ast_ok:
                print(f"      - ❌ Minimum steel requirement not met")
        else:
            print(f"   ❌ FAIL {location.replace('_', ' ').title()}: No suitable spacing found")
            all_passed = False

    # Torsional reinforcement summary
    if Ast_prov_positive_short is not None:
        print(f"\n🔗 TORSIONAL REINFORCEMENT SUMMARY:")
        if slab_boundary == "interior":
            print(f"   ✅ Interior slab - No torsional reinforcement required")
        else:
            if torsional_spacing:
                print(f"   ✅ PROVIDE: Y{rebar_diameter} @ {torsional_spacing} c/c at discontinuous corners")
            else:
                print(f"   ❌ No suitable spacing found for torsional reinforcement")
                all_passed = False

    # Deflection check summary
    deflection_failed = False
    if deflection_results:
        print(f"\n📏 DEFLECTION CHECK SUMMARY:")
        for span, result in deflection_results.items():
            if result:
                print(f"   ✅ {span.replace('_', ' ').title()}: PASS")
            else:
                print(f"   ❌ {span.replace('_', ' ').title()}: FAIL")
                deflection_failed = True
                all_passed = False
    
    # Shear check summary - ADDED HERE
    print(f"\n🔪 SHEAR CHECK SUMMARY:")
    if v is not None and Vu is not None:
        if v < Vu:
            print(f"   ✅ SHEAR OK: v ({v:.3f} N/mm²) < Vu ({Vu:.3f} N/mm²)")
        else:
            print(f"   ❌ SHEAR FAIL: v ({v:.3f} N/mm²) ≥ Vu ({Vu:.3f} N/mm²)")
            all_passed = False
    
    # Crack control summary - ADDED HERE
    print(f"\n🔍 CRACK CONTROL SUMMARY:")
    if crack_control_ok:
        print(f"   ✅ ALL CRACK CONTROL REQUIREMENTS MET")
    else:
        print(f"   ⚠️ SOME CRACK CONTROL REQUIREMENTS NOT MET")
        all_passed = False

    # Optimization suggestions
    if has_over_reinforcement:
        print(f"\n💡 OPTIMIZATION SUGGESTIONS:")
        print(f"   - Consider using lower diameter bars to reduce excess steel")
        print(f"   - Try increasing the rebar spacings within the crack control limit")
        print(f"   - This will reduce material costs and improve constructability")

    # Return comprehensive status
    # Design is successful if: minimum steel OK, deflection OK, shear OK, crack control OK
    # Over-reinforcement does NOT constitute failure
    design_successful = all_passed and not deflection_failed and shear_ok and crack_control_ok
    return design_successful, deflection_failed, actual_ratio, allowable_ratio

# Main execution with automatic adjustments
print("🚀 STARTING SLAB DESIGN...")

design_successful = False
deflection_failed = False
max_iterations = 10
iteration = 1
max_slab_depth = 500  # Maximum practical slab depth in mm

while iteration <= max_iterations and not design_successful:
    print(f"\n{'='*60}")
    print(f"ITERATION {iteration}")
    print(f"Current Slab Depth: {slab_depth}mm, Effective Depth: {effective_depth:.1f}mm")
    print(f"{'='*60}")
    
    design_successful, deflection_failed, actual_ratio, allowable_ratio = perform_design()
    
    if not design_successful:
        if deflection_failed and iteration < max_iterations:
            # Check if we've reached maximum practical slab depth
            if slab_depth >= max_slab_depth:
                print(f"\n💥 MAXIMUM SLAB DEPTH REACHED: {max_slab_depth}mm")
                print(f"   Cannot satisfy deflection requirements with practical slab depth")
                break
            
            print(f"\n🔄 DEFLECTION FAILURE - AUTO INCREASING SLAB DEPTH BY 25mm...")
            slab_depth += 25
            effective_depth = slab_depth - concrete_cover - rebar_diameter/2
            print(f"New Slab Depth: {slab_depth}mm")
            print(f"New Effective Depth: {effective_depth:.1f}mm")
            iteration += 1
        else:
            # Other failures (not deflection) - break out
            print(f"\n💥 DESIGN FAILED due to non-deflection issues!")
            break
    else:
        print(f"\n🎉 DESIGN SUCCESSFUL!")
        break

# Final results
if design_successful:
    print(f"\n✅ FINAL DESIGN COMPLETED SUCCESSFULLY!")
    print(f"   Final Slab Depth: {slab_depth:.1f} mm")
    print(f"   Final Effective Depth: {effective_depth:.1f} mm")
    print(f"   Total Depth Increase: {slab_depth - original_slab_depth:.1f} mm")
    print(f"   Iterations required: {iteration}")
elif deflection_failed:
    print(f"\n💥 DEFLECTION DESIGN FAILED after {iteration} iterations!")
    print(f"   Deflection check failed: Actual (Lx/d) = {actual_ratio:.2f} > Allowable = {allowable_ratio:.2f}")
    print(f"   Consider:")
    print(f"   - Increasing slab depth")
    print(f"   - Increasing concrete grade")
    print(f"   - decreasing the slab span of interest")
else:
    print(f"\n💥 DESIGN FAILED after {iteration} iterations due to other issues!")
