import fitz  # PyMuPDF
import re
from collections import defaultdict

def extract_text_from_pdf(pdf_path):
    """Extracts text from a PDF and stores page numbers."""
    doc = fitz.open(pdf_path)
    text_data = {}

    for page_num in range(len(doc)):
        text = doc[page_num].get_text("text")
        text_data[page_num + 1] = text  # Store with 1-based page numbers

    return text_data

def find_terms_in_pdf(pdf_text_data, index_terms):
    """Finds occurrences of index terms in the extracted PDF text."""
    term_locations = defaultdict(set)

    for term in index_terms:
        term_pattern = re.compile(rf'\b{re.escape(term)}\b', re.IGNORECASE)

        for page_num, text in pdf_text_data.items():
            if term_pattern.search(text):
                term_locations[term].add(page_num)

    return term_locations

def main(): # DO NOT DO PAGE 586 IN INDEX, CHRIS HAS DONE IT MANUALLY
    pdf_path = r"C:\Users\radic\Downloads\2025-2026 Catalog Draft.pdf"  # Update with your file path
    index_terms = [
        "Seat Adjustment Springs for Piper Aircraft",
        "Adjustable Elevator Neutral Rigging Tool",
        "Kroil and AeroKroil Penetrating",
        "AG-CAT Aircraft Cables",
        "Aileron Bellcrank Bushing",
        "Aluminum Aileron Hinge",
        "Aileron Hinges",
        "Aileron Rod Assembly for Piper",
        "Aileron, Elevator, Elevator Trim, Flap and Rudder Skins for Cessna",
        "Trim Wheel Shafts and Sprockets for Cessna",
        "Aileron Trim and Flap Indicator Cables for Cessna Caravan",
        "Aileron Trim Sprocket",
        "Airstair Door Latch Cables",
        "Control Arms, Shafts, and Bearing Housings for Cessna Air Boxes",
        "Airbox to Carburetor Gaskets",
        "Air Filter Dome for PA18-150",
        "McFarlane offers a huge selection of plastic and fiberglass trim and fairings", #THIS WAS ORIGINALLY COWL FAIRINGS, TEXT CUT OUT FROM 25-26 CATALOG
        "EGT/CHT/TIT System",
        "Controls: Piper Aircraft",
        "Alternator Coupling Tool Kit",
        "Alternator Adjust Arm",
        "V-Belts for Cessna and Piper Aircraft",
        "AN Bolts",
        "Chair Leg Stud Quick Release Anchor",
        "Cargo Tie Down Fittings for Brownline Style Track",
        "Tail Cone Angle Kit",
        "Complete anti-corrosion solutions for airframe",
        "Interior Plastic Trim for Cessna, Piper, Beechcraft, and Mooney Aircraft",
        "Is it Safe",
        "Why is a hydraulic Shimmy Dampener better than a rubber Dampener",
        "Can You Stop Nose Gear Shimmy",
        "What Does Temperature Compensated Mean",
        "Removing Torque Link Bushings",
        "Cap, Assist Strap",
        "Cowl Attach Plates and Bushings for Piper Aircraft",
        "STC Repair Kit for Continental Steel Carburetor Heat Boxes",
        "AvJack",
        "Oil and Oil Filter Analysis Test Kits",
        "Don’t lose an airplane because of a broken aluminum axle",
        "Helio H-295 Courier Aircraft",
        "Landing Gear U-Bolt for Cessna Aircraft",
        "Landing Gear Box Shims",
        "Baby Bushwheel",
        "Original Cessna Shimmy Dampener Components",
        "Baffle Seal Material", #108-124, this one seemed difficult
        "Intercylinder Baffles",
        "Interior Plastic",
        "Placards",
        "Scoring Tool",
        "Baffle Seal Kit",
        "Baffle Seal Material",
        "Oil Cooler Baffle",
        "Interior Plastic", #Compartment Panel same pages as Interior Plastic = Same Reference?
        "Baggage Door Latch",
        "Lock Kits for Piper",
        "Extended Baggage Kit",
        "Baggage Door Latch", #Skip, new product, similar to Door latch
        "Balancing Bushing Kit",
        "Tire Balancers",
        "Barrel Stop",
        "Lightweight Dry Battery",
        "Firewall Mounted Battery Rack",
        "Battery Box Cover",
        "EarthX",
        "Firewall Mounted Battery Rack", #Same as Battery Box?
        "Bearing, Main Gear",
        "Bearing Cone",
        "Bearing Cup",
        "Elevator and Rudder Bearing",
        "Fuel Selector and Fuel Shut-Off Valves",
        "Rudder and Elevator Hinge Bearing Kits for Cessna Caravan Aircraft",
        "Control Arms, Shafts, and Bearing Housings for Cessna Air Boxes",
        "Needle Bearing for Caravan",
        "Bearing, Main Gear",
        "Stabilizer Jack Screw Pin",
        "Shimmy Dampeners",
        "Nose Gear Shock Strut",
        "Tail Wheel Fork Bearing",
        "Wheel Bearing Cups and Cones",
        "P/N MC6057", #Cable Stop
        "Door and Window Seals",
        "Flight Control Cables and Chains", #Shortened from multiple pages to 1
        "Main and Nose Strut Seal and Repair Kits",
        "Main and Nose Strut Seal and Repair Kits",
        "Beechcraft Interior Plastic Trim",
        "MCS191783-16", #Bellanca Engine Control
        "Hinge and Bellcrank Bearing for Cessna",
        "V-Belts for Lycoming & Continental Engines",
        "Bi-Flex",
        "Fuel Cap Seals",
        "Brake Bleeder Valves",
        "Block 104, 421-422 FIND ME MANUALLY",
        "Bolt, AN Hardware 506-507 ALSO WEIRD FIND ME MANUALLY",
        "Bolt Style Wire Clamps",
        "Tail Tie Down Eye Bolts"
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    ]  # Replace with actual terms

    # Extract text from the PDF
    pdf_text_data = extract_text_from_pdf(pdf_path)

    # Find terms in the PDF
    term_occurrences = find_terms_in_pdf(pdf_text_data, index_terms)

    # Output results
    for term in index_terms:  # Ensure all terms are checked
        if term in term_occurrences and term_occurrences[term]:
            print(f"'{term}' found on pages: {sorted(term_occurrences[term])}")
        else:
            print(f"'{term}' not found in the document.")

if __name__ == "__main__":
    main()
