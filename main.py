import os

def process_results():
    input_file = "clean_data/results.txt"
    output_file = "raw_data/results.txt"
    error_file = "raw_data/errors.txt"
    
    os.makedirs("raw_data", exist_ok=True)
    
    results = {}
    successful_lines = []
    error_lines = []
    
    try:
        with open(input_file, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: {input_file} not found")
        return
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        try:
            parts = line.split(',')
            if len(parts) != 5:
                raise ValueError(f"Expected 5 parts, got {len(parts)}")
            
            year = int(parts[0])
            discipline = parts[1]
            country = parts[2]
            medal_type = parts[3]
            number_of_medals = int(parts[4])
            
            key = f"{year}_{discipline}_{country}"
            results[key] = {
                'year': year,
                'discipline': discipline,
                'country': country,
                'type': medal_type,
                'number_of_medals': number_of_medals
            }
            
            successful_lines.append(line)
            
        except Exception as e:
            error_lines.append(f"{line} | Error: {str(e)}")
    
    with open(output_file, 'w') as f:
        for line in successful_lines:
            f.write(line + '\n')
    
    with open(error_file, 'w') as f:
        for line in error_lines:
            f.write(line + '\n')
    
    print(f"Processed {len(lines)} lines")
    print(f"Successful: {len(successful_lines)}")
    print(f"Errors: {len(error_lines)}")
    print(f"\nResults dictionary has {len(results)} entries")
    
    return results

if __name__ == "__main__":
    results = process_results()
    if results:
        print("\nSample entries:")
        for i, (key, value) in enumerate(results.items()):
            if i >= 3:
                break
            print(f"  {key}: {value}")
