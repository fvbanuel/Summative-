def filter_metar_reports(
        metar_list:list[str], 
        weather_codes:list[str]
        ) -> dict[str,list[str]]:
    """Filters raw METAR data from different airports

    Args:
        metar_list(list[str]): 
            Contains raw METAR data from different airports.
            Each string begins with the airport's ICAO code of 4 uppercase
            letters followed by a full METAR report.
        
        weather_codes(list[str]): 
            A list of two-letter uppercase weather codes
            to filter the METAR data. These include the strings 'RA'(rain),
            'FG'(fog), and 'SN'(snow). For 'RA' and 'SN', special modifiers
            to indicate intensity: '+'  -> heavy, '-' -> light.
        
    Returns:
        dict[str,list[str]]: 
            A dictionary where each key is an ICAO code with
            at least one exactly matching weather code in its METAR report, and
            the corresponding values is a list of the matching weather code(s).

    Raises:
        ValueError: If any weather code in weather_codes is not exactly
        two uppercase letters OR if a string in metar_list does not start 
        with a valid ICAO code of 4 uppercase letters.

    """
    for code in weather_codes:
        if len(code) != 2 or not code.isupper() or not code.isalpha():
            raise ValueError(f"Invalid weather code: {code}")

    for metar in metar_list:
        if len(metar) < 4 or not metar[:4].isupper() or not metar[:4].isalpha():
            raise ValueError(f"Invalid METAR report: {metar}")
        elif len(metar) > 4 and metar[4] != ' ':
            #checks for invalid reports staring with codes like 'LFPGG'
            raise ValueError(f"Invalid METAR report: {metar}")
    
    #Capitalised characters and digits for illegal substrings
    alpha_char = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
    filtered_reports = {}
    for metar in metar_list:
        icao_code = metar[:4]
        matches = []
        for code in weather_codes:
            #Illegal substrings list
            code_char= [code + char for char in alpha_char]
            if '+'+ code in metar:
                matches.append('+' + code)
            elif '-'+ code in metar:
                matches.append('-' + code)
                #must not match illegal substrings like 'RAG','FGH' etc.
            elif (" " + code in metar) and
                 (all(st not in metar for st in code_char)):
                matches.append( code)

        if matches:
            filtered_reports[icao_code] = matches
    return filtered_reports

