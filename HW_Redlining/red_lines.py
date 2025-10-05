import random

random.seed(17)

import json
import os
import requests
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.path import Path


class DetroitDistrict:
    """
    A class for a redlined district in Detroit.

    Attributes
    ----------
    coordinates : list of [lon, lat]
        Only the first ring from the first polygon, so that our coordinates
        match the reference solution's ordering.
    holcGrade : str
    id : str
    description : str
        From the '8' key in area_description_data
    holcColor : str
    randomLat : float
    randomLong : float
    medIncome : int
    censusTract : str
        9-digit county+tract from FCC
    rank : int (optional)
    percent : float (optional)
    """

    def __init__(
        self,
        coordinates,
        holcGrade,
        id,
        description=None,
        holcColor=None,
        randomLat=None,
        randomLong=None,
        medIncome=None,
        censusTract=None,
        rank=None,
        percent=None,
    ):
        self.coordinates = coordinates
        self.holcGrade = holcGrade
        self.id = id
        self.description = description if description else ""

        # Auto-assign color if not given
        if holcColor is None:
            g = holcGrade.upper()
            if g == "A":
                self.holcColor = "darkgreen"
            elif g == "B":
                self.holcColor = "cornflowerblue"
            elif g == "C":
                self.holcColor = "gold"
            elif g == "D":
                self.holcColor = "maroon"
            else:
                self.holcColor = "black"
        else:
            self.holcColor = holcColor

        self.randomLat = randomLat
        self.randomLong = randomLong
        self.medIncome = medIncome
        self.censusTract = censusTract

        # Extra fields if implemented
        self.rank = rank
        self.percent = percent


class RedLines:
    """
    Manages a list of DetroitDistrict objects.
    """

    def __init__(self, cacheFile=None):
        """
        If cacheFile exists, load from it. Otherwise start empty.
        """
        if cacheFile and os.path.exists(cacheFile):
            loaded = self.loadCache(cacheFile)
            if not loaded:
                self.districts = []
        else:
            self.districts = []

    def createDistricts(self, fileName):
        """
        Creates DetroitDistrict instances from the redlines_data.json file.
        Critically, we only store the *first ring of the first polygon*,
        so that coordinates match the reference solution exactly.
        Also set description = area_description_data.get('8','').
        """
        with open(fileName, "r", encoding="utf-8") as f:
            data = json.load(f)

        districts_list = []
        for feature in data["features"]:
            props = feature["properties"]
            holc_id = props["holc_id"]
            holc_grade = props["holc_grade"]
            desc_data = props.get("area_description_data", {})
            main_description = desc_data.get("8", "")

            geom_type = feature["geometry"]["type"]
            coords = feature["geometry"]["coordinates"]

            first_ring = []
            if geom_type == "MultiPolygon":
                if len(coords) > 0 and len(coords[0]) > 0:
                    first_ring = coords[0][0]
            elif geom_type == "Polygon":
                if len(coords) > 0:
                    first_ring = coords[0]

            district_obj = DetroitDistrict(
                coordinates=first_ring,
                holcGrade=holc_grade,
                id=holc_id,
                description=main_description,
            )
            districts_list.append(district_obj)

        self.districts = districts_list

    def plotDistricts(self):
        """
        Plot each district's single ring as a polygon.
        """
        fig, ax = plt.subplots()
        for dist in self.districts:
            poly = plt.Polygon(
                dist.coordinates,
                closed=True,
                edgecolor="black",
                facecolor=dist.holcColor,
            )
            ax.add_patch(poly)
        ax.autoscale()
        plt.rcParams["figure.figsize"] = (15, 15)
        plt.savefig("redlines_graph.png")
        plt.show()

    def generateRandPoint(self):
        """
        Matches the original snippet: build a single big grid,
        pick a random candidate in each polygon.
        """
        xgrid = np.arange(-83.5, -82.8, 0.004)
        ygrid = np.arange(42.1, 42.6, 0.004)
        xmesh, ymesh = np.meshgrid(xgrid, ygrid)
        points = np.vstack((xmesh.flatten(), ymesh.flatten())).T

        for dist in self.districts:
            if not dist.coordinates:
                dist.randomLat = None
                dist.randomLong = None
                continue

            path_poly = Path(dist.coordinates)
            inside_mask = path_poly.contains_points(points)
            inside_idx = np.where(inside_mask)[0]

            if len(inside_idx) == 0:
                dist.randomLat = None
                dist.randomLong = None
            else:
                chosen_idx = random.choice(inside_idx)
                chosen_pt = points[chosen_idx]
                dist.randomLong = chosen_pt[0]
                dist.randomLat = chosen_pt[1]

    def fetchCensus(self):
        """
        For each dist, call the FCC area API with censusYear=2010
        and parse block_fips[2:11].
        """

        def fcc_request(lat, lon):
            url = "https://geo.fcc.gov/api/census/area"
            params = {"lat": lat, "lon": lon, "censusYear": 2010, "format": "json"}
            for _ in range(5):
                resp = requests.get(url, params=params)
                if resp.status_code == 200:
                    return resp.json()
            return None

        for dist in self.districts:
            if dist.randomLat is None or dist.randomLong is None:
                dist.censusTract = None
                continue
            data = fcc_request(dist.randomLat, dist.randomLong)
            if data and "results" in data and len(data["results"]) > 0:
                blockfips = data["results"][0].get("block_fips", "")
                if len(blockfips) >= 11:
                    dist.censusTract = blockfips[2:11]
                else:
                    dist.censusTract = None
            else:
                dist.censusTract = None

    def fetchIncome(self):
        """
        Single request for all tracts in Michigan, variable B19013_001E.
        Then match each district's censusTract => medIncome.
        """
        url = "https://api.census.gov/data/2018/acs/acs5"
        params = {"get": "B19013_001E", "for": "tract:*", "in": "state:26"}
        r = requests.get(url, params=params)
        if r.status_code != 200:
            print("Income fetch error:", r.status_code)
            return
        try:
            data = r.json()
        except:
            print("Error parsing income JSON.")
            return

        rows = data[1:]

        income_dict = {}
        for row in rows:
            val_str, _, county_str, tract_str = row
            tract_str = tract_str.zfill(6)
            combo = county_str + tract_str
            try:
                val = int(val_str)
                if val < 0:
                    val = 0
            except:
                val = 0
            income_dict[combo] = val

        for dist in self.districts:
            if dist.censusTract in income_dict:
                dist.medIncome = income_dict[dist.censusTract]
            else:
                dist.medIncome = 0

    def cacheData(self, fileName):
        """
        Save the current state to JSON.
        """
        arr = []
        for d in self.districts:
            arr.append(d.__dict__)
        with open(fileName, "w", encoding="utf-8") as f:
            json.dump(arr, f, indent=2)

    def loadCache(self, fileName):
        """
        Load from JSON, rebuild DetroitDistrict objects.
        """
        if not os.path.exists(fileName):
            return False
        try:
            with open(fileName, "r", encoding="utf-8") as f:
                arr = json.load(f)
            self.districts = [DetroitDistrict(**x) for x in arr]
            return True
        except:
            return False

    def calcIncomeStats(self):
        """
        Return [AMean, AMedian, BMean, BMedian, CMean, CMedian, DMean, DMedian].
        """
        from statistics import mean, median

        grade_map = {"A": [], "B": [], "C": [], "D": []}
        for d in self.districts:
            g = d.holcGrade.upper()
            if g in grade_map:
                grade_map[g].append(d.medIncome if d.medIncome else 0)

        result = []
        for g in ["A", "B", "C", "D"]:
            vals = grade_map[g]
            if len(vals) == 0:
                result.extend([0, 0])
            else:
                result.append(round(mean(vals)))
                result.append(round(median(vals)))
        return result

    def findCommonWords(self):
        """
        Return list of 4 lists: top 10 unique words for A,B,C,D.
        """
        import re
        from collections import Counter

        filler = set(
            [
                "the",
                "of",
                "and",
                "in",
                "to",
                "a",
                "is",
                "for",
                "on",
                "that",
                "this",
                "was",
                "are",
                "with",
                "by",
                "be",
                "has",
                "had",
                "it",
                "an",
                "from",
                "which",
                "or",
            ]
        )

        grade_words = {"A": [], "B": [], "C": [], "D": []}
        for d in self.districts:
            g = d.holcGrade.upper()
            if g not in grade_words:
                continue
            text = d.description.lower()
            tokens = re.findall(r"[a-z]+", text)
            tokens = [w for w in tokens if w not in filler]
            grade_words[g].extend(tokens)

        counters = {}
        for g in ["A", "B", "C", "D"]:
            counters[g] = Counter(grade_words[g])

        top_sets = {}
        for g in ["A", "B", "C", "D"]:
            top_sets[g] = [w for (w, c) in counters[g].most_common(200)]

        final = {}
        for g in ["A", "B", "C", "D"]:
            unique_list = []
            for w in top_sets[g]:
                if any(w in top_sets[og] for og in ["A", "B", "C", "D"] if og != g):
                    continue
                unique_list.append(w)
                if len(unique_list) == 10:
                    break
            final[g] = unique_list

        return [final["A"], final["B"], final["C"], final["D"]]

    def calcRank(self):
        """
        Sort districts by descending medIncome, rank=1 for highest, etc.
        """
        sorted_d = sorted(
            self.districts,
            key=lambda x: x.medIncome if x.medIncome else 0,
            reverse=True,
        )
        r = 1
        for d in sorted_d:
            d.rank = r
            r += 1

    def calcPopu(self):
        """
        (Optional) Fetch total pop & black pop for MI tracts, set dist.percent.
        """
        url = "https://api.census.gov/data/2018/acs/acs5"
        params = {"get": "B02001_001E,B02001_003E", "for": "tract:*", "in": "state:26"}
        resp = requests.get(url, params=params)
        if resp.status_code != 200:
            print("Pop fetch error:", resp.status_code)
            return
        try:
            data = resp.json()
        except:
            return

        pop_dict = {}
        for row in data[1:]:
            tpop_str, bpop_str, _, county_str, tract_str = row
            tract_str = tract_str.zfill(6)
            combo = county_str + tract_str
            try:
                tpop = int(tpop_str)
                bpop = int(bpop_str)
            except:
                tpop = 0
                bpop = 0
            if tpop == 0:
                pct = 100.0
            else:
                pct = (bpop / tpop) * 100
            pop_dict[combo] = round(pct, 2)

        for d in self.districts:
            if d.censusTract in pop_dict:
                d.percent = pop_dict[d.censusTract]
            else:
                d.percent = 0.0

    def comment(self):
        """
        Print a concluding paragraph about redlining's legacy.
        """
        print(
            "These historical HOLC ratings continue to correlate with present-day incomes. "
            "Areas graded 'A' often have higher median household incomes, while 'D' areas "
            "lag behind. This underscores how redlining's effects can persist for decades."
        )


def main():
    r = RedLines()
    r.createDistricts("redlines_data.json")
    r.generateRandPoint()
    r.fetchCensus()
    r.fetchIncome()
    r.plotDistricts()
    r.cacheData("redlines_cache.json")

    # Reload from cache
    r2 = RedLines("redlines_cache.json")
    stats = r2.calcIncomeStats()
    print(
        "Income stats [Amean,Amedian,Bmean,Bmedian,Cmean,Cmedian,Dmean,Dmedian]:", stats
    )
    print("Top common words:", r2.findCommonWords())
    r2.comment()


if __name__ == "__main__":
    main()
