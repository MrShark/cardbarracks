import click
import os
import csv
import collections
import json

import cardbarracks.input
import cardbarracks.cards
import cardbarracks.output


@click.command()
@click.option('-c', '--cardformat', default="use_me",
              help='Cardformat')
@click.argument('barrackfile')
def script(cardformat, barrackfile):
    cardclass = cardbarracks.cards.get_class(cardformat)
    pdf = cardbarracks.output.pdffile("out.pdf", cardclass)
    barrackfile = os.path.abspath(barrackfile)
    os.chdir(os.path.dirname(barrackfile))
    barrackfile = os.path.basename(barrackfile)
    for grunt in cardbarracks.input.readfile(barrackfile):
        card = cardclass(grunt)
        pdf.add_card(card)
    pdf.close()


@click.command()
@click.argument('csvfile')
def csv2json(csvfile):
    grunts = []
    with open(csvfile, 'r') as infile:
        gruntreader = csv.DictReader(infile)
        for row in gruntreader:
            in_dict = dict(row)
            out_dict = {}
            out_dict["movement"] = in_dict["movement"]
            out_dict["type"] = in_dict["type"]
            out_dict["desc"] = in_dict["description"]
            out_dict["notes"] = in_dict["Notes"]
            out_dict["image"] = in_dict["image"]
            out_dict["name"] = in_dict["name"]
            out_dict["elan"] = in_dict["elan"]
            out_dict["points"] = in_dict["points"]
            out_dict["force"] = in_dict["force"]
            if not in_dict["weapon_2_name"]:
                out_dict["weapons"] = ((in_dict["weapon_1_name"],
                                        int(in_dict["weapon_1_range"])),)
            else:
                out_dict["weapons"] = ((in_dict["weapon_1_name"],
                                        int(in_dict["weapon_1_range"])),
                                        (in_dict["weapon_2_name"],
                                        int(in_dict["weapon_2_range"])))

            grunts.append(out_dict)

    with open(os.path.splitext(csvfile)[0]+".json", 'w') as outfile:
        for grunt in grunts:
            outfile.write(json.dumps(grunt)+"\n")
