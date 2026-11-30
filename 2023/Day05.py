import aoc_lube
import math
import re

aoc_year = 2023
aoc_day = 5
raw_input = aoc_lube.fetch(aoc_year, aoc_day)


def get_data():
    return [line + '\n' for line in raw_input.splitlines()]


def part1():
    input = get_data()
    seeds = []
    section = 'seeds'
    active = True

    def convert(source, destination, row):
        nonlocal active
        nonlocal seeds
        if not active:
            if re.match(f'{source}-to-{destination} map:', row):
                active = True
            return False
        found = [int(i) for i in re.findall('(\\d+)', row)]
        if len(found) == 3:
            for seed_e in seeds:
                if found[1] <= seed_e[source] <= found[1] + found[2]:
                    seed_e[destination] = found[0] + (seed_e[source] - found[1])
            return False
        else:
            for seed_d in seeds:
                if destination not in seed_d:
                    seed_d[destination] = seed_d[source]
            return True
    for row in input:
        if section == 'seeds':
            if re.match('seeds: ', row):
                found = re.findall('(\\d+)', row)
                for seed in found:
                    seeds.append({'seed': int(seed)})
                section = 'soil'
                active = False
            continue
        if section == 'soil':
            if convert('seed', 'soil', row):
                active = False
                section = 'fertilizer'
            continue
        if section == 'fertilizer':
            if convert('soil', 'fertilizer', row):
                active = False
                section = 'water'
            continue
        if section == 'water':
            if convert('fertilizer', 'water', row):
                active = False
                section = 'light'
            continue
        if section == 'light':
            if convert('water', 'light', row):
                active = False
                section = 'temperature'
            continue
        if section == 'temperature':
            if convert('light', 'temperature', row):
                active = False
                section = 'humidity'
            continue
        if section == 'humidity':
            if convert('temperature', 'humidity', row):
                active = False
                section = 'location'
            continue
        if section == 'location':
            if convert('humidity', 'location', row):
                active = False
                section = 'done'
            continue
    convert('humidity', 'location', '')
    output = seeds[0]
    for seed_o in seeds:
        if output['location'] > seed_o['location']:
            output = seed_o
    output_value = output['location']
    print(f'part 1 answer: {output_value}')
    return output_value


def part2():
    input = get_data()
    seeds = []
    section = 'seeds'
    active = True

    def convert(source, destination, row):
        nonlocal active
        nonlocal seeds
        if not active:
            if re.match(f'{source}-to-{destination} map:', row):
                active = True
            return False
        found = [int(i) for i in re.findall('(\\d+)', row)]
        if len(found) == 3:
            map_destination = found[0]
            map_source = found[1]
            map_range = found[2]
            for seed_e in seeds:
                if f'{destination}_start' in seed_e:
                    continue
                if map_source <= seed_e[f'{source}_start'] <= map_source + map_range and map_source <= seed_e[f'{source}_end'] <= map_source + map_range:
                    seed_e[f'{destination}_start'] = map_destination + (seed_e[f'{source}_start'] - map_source)
                    seed_e[f'{destination}_end'] = map_destination + (seed_e[f'{source}_end'] - map_source)
                elif map_source <= seed_e[f'{source}_start'] <= map_source + map_range:
                    diff = map_source + map_range - seed_e[f'{source}_start']
                    seed_range = seed_e[f'{source}_end'] - seed_e[f'{source}_start']
                    new_seed = seed_e.copy()
                    for key in seed_e.keys():
                        if key.endswith('_start'):
                            seed_e[key] += diff + 1
                    for key in new_seed.keys():
                        if key.endswith('_end'):
                            new_seed[key] -= seed_range - diff
                    new_seed[f'{destination}_start'] = map_destination + (new_seed[f'{source}_start'] - map_source)
                    new_seed[f'{destination}_end'] = map_destination + (new_seed[f'{source}_end'] - map_source)
                    seeds.append(new_seed)
                elif map_source <= seed_e[f'{source}_end'] <= map_source + map_range:
                    diff = seed_e[f'{source}_end'] - map_source
                    seed_range = seed_e[f'{source}_end'] - seed_e[f'{source}_start']
                    new_seed = seed_e.copy()
                    for key in seed_e.keys():
                        if key.endswith('_end'):
                            seed_e[key] -= diff
                    for key in new_seed.keys():
                        if key.endswith('_start'):
                            new_seed[key] += seed_range - diff
                    new_seed[f'{destination}_start'] = map_destination + (new_seed[f'{source}_start'] - map_source)
                    new_seed[f'{destination}_end'] = map_destination + (new_seed[f'{source}_end'] - map_source)
                    seeds.append(new_seed)
                elif seed_e[f'{source}_start'] <= map_source and seed_e[f'{source}_end'] >= map_source + map_range:
                    befor_seed = seed_e.copy()
                    after_seed = seed_e.copy()
                    for key in befor_seed.keys():
                        if key.endswith('_end'):
                            befor_seed[key] -= seed_e[f'{source}_end'] - map_source + 1
                    for key in after_seed.keys():
                        if key.endswith('_start'):
                            after_seed[key] += map_source + map_range - seed_e[f'{source}_start'] + 1
                    seeds.append(befor_seed)
                    seeds.append(after_seed)
                    for key in seed_e.keys():
                        if key.endswith('_start'):
                            seed_e[key] += map_source - seed_e[f'{source}_start']
                        if key.endswith('_end'):
                            seed_e[key] -= seed_e[f'{source}_end'] - (map_source + map_range)
                    seed_e[f'{destination}_start'] = map_destination + (seed_e[f'{source}_start'] - map_source)
                    seed_e[f'{destination}_end'] = map_destination + (seed_e[f'{source}_end'] - map_source)
            return False
        else:
            for seed_d in seeds:
                if f'{destination}_start' not in seed_d:
                    seed_d[f'{destination}_start'] = seed_d[f'{source}_start']
                    seed_d[f'{destination}_end'] = seed_d[f'{source}_end']
            return True
    for row in input:
        if section == 'seeds':
            if re.match('seeds: ', row):
                found = re.findall('(\\d+)', row)
                ranges = []
                first = None
                for a in found:
                    if first is None:
                        first = int(a)
                        continue
                    seeds.append({'seed_start': first, 'seed_end': first + int(a)})
                    first = None
                section = 'soil'
                print(f'starting {section}')
                active = False
            continue
        if section == 'soil':
            if convert('seed', 'soil', row):
                active = False
                section = 'fertilizer'
                print(f'starting {section}')
            continue
        if section == 'fertilizer':
            if convert('soil', 'fertilizer', row):
                active = False
                section = 'water'
                print(f'starting {section}')
            continue
        if section == 'water':
            if convert('fertilizer', 'water', row):
                active = False
                section = 'light'
                print(f'starting {section}')
            continue
        if section == 'light':
            if convert('water', 'light', row):
                active = False
                section = 'temperature'
                print(f'starting {section}')
            continue
        if section == 'temperature':
            if convert('light', 'temperature', row):
                active = False
                section = 'humidity'
                print(f'starting {section}')
            continue
        if section == 'humidity':
            if convert('temperature', 'humidity', row):
                active = False
                section = 'location'
                print(f'starting {section}')
            continue
        if section == 'location':
            if convert('humidity', 'location', row):
                active = False
                section = 'evaluate'
                print(f'starting {section}')
            continue
    convert('humidity', 'location', '')
    output = seeds[0]
    for seed_o in seeds:
        if output['location_start'] > seed_o['location_start']:
            output = seed_o
    output_value = output['location_start']
    print(f'part 2 answer: {output_value}')
    return output_value


aoc_lube.submit(aoc_year, aoc_day, 1, part1, True)
aoc_lube.submit(aoc_year, aoc_day, 2, part2, True)
