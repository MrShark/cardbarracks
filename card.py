# To use this code, make sure you
#
#     import json
#
# and then, to convert JSON from a string, do
#
#     result = coordinate_from_dict(json.loads(json_string))

from typing import Any, Optional, List, TypeVar, Type, cast, Callable
from enum import Enum


T = TypeVar("T")
EnumT = TypeVar("EnumT", bound=Enum)


def from_int(x: Any) -> int:
    assert isinstance(x, int) and not isinstance(x, bool)
    return x


def to_enum(c: Type[EnumT], x: Any) -> EnumT:
    assert isinstance(x, c)
    return x.value


def from_str(x: Any) -> str:
    assert isinstance(x, str)
    return x


def to_class(c: Type[T], x: Any) -> dict:
    assert isinstance(x, c)
    return cast(Any, x).to_dict()


def from_none(x: Any) -> Any:
    assert x is None
    return x


def from_union(fs, x):
    for f in fs:
        try:
            return f(x)
        except:
            pass
    assert False


def from_list(f: Callable[[Any], T], x: Any) -> List[T]:
    assert isinstance(x, list)
    return [f(y) for y in x]


class TheGruntzSchema:
    points: int
    things: int

    def __init__(self, points: int, things: int) -> None:
        self.points = points
        self.things = things

    @staticmethod
    def from_dict(obj: Any) -> 'TheGruntzSchema':
        assert isinstance(obj, dict)
        points = from_int(obj.get("points"))
        things = from_int(obj.get("things"))
        return TheGruntzSchema(points, things)

    def to_dict(self) -> dict:
        result: dict = {}
        result["points"] = from_int(self.points)
        result["things"] = from_int(self.things)
        return result


class TypeOfForce(Enum):
    HEAVY_VEHICLE = "Heavy Vehicle"
    INFANTRY = "Infantry"
    LIGHT_VEHICLE = "Light Vehicle"
    SUPER_HEAVY_VEHICLE = "Super-Heavy Vehicle"


class StatisticsForTheUsemeGame:
    elan: int
    movement: int
    points: int
    type: TypeOfForce

    def __init__(self, elan: int, movement: int, points: int, type: TypeOfForce) -> None:
        self.elan = elan
        self.movement = movement
        self.points = points
        self.type = type

    @staticmethod
    def from_dict(obj: Any) -> 'StatisticsForTheUsemeGame':
        assert isinstance(obj, dict)
        elan = from_int(obj.get("elan"))
        movement = from_int(obj.get("movement"))
        points = from_int(obj.get("points"))
        type = TypeOfForce(obj.get("type"))
        return StatisticsForTheUsemeGame(elan, movement, points, type)

    def to_dict(self) -> dict:
        result: dict = {}
        result["elan"] = from_int(self.elan)
        result["movement"] = from_int(self.movement)
        result["points"] = from_int(self.points)
        result["type"] = to_enum(TypeOfForce, self.type)
        return result


class WeaponPropertiesFromGruntz:
    damage: int
    range: int

    def __init__(self, damage: int, range: int) -> None:
        self.damage = damage
        self.range = range

    @staticmethod
    def from_dict(obj: Any) -> 'WeaponPropertiesFromGruntz':
        assert isinstance(obj, dict)
        damage = from_int(obj.get("Damage"))
        range = from_int(obj.get("Range"))
        return WeaponPropertiesFromGruntz(damage, range)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Damage"] = from_int(self.damage)
        result["Range"] = from_int(self.range)
        return result


class WeaponPropertiesFromUseMe:
    range: int

    def __init__(self, range: int) -> None:
        self.range = range

    @staticmethod
    def from_dict(obj: Any) -> 'WeaponPropertiesFromUseMe':
        assert isinstance(obj, dict)
        range = from_int(obj.get("Range"))
        return WeaponPropertiesFromUseMe(range)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Range"] = from_int(self.range)
        return result


class TheItemsSchema:
    gruntz: WeaponPropertiesFromGruntz
    type: str
    use_me: WeaponPropertiesFromUseMe

    def __init__(self, gruntz: WeaponPropertiesFromGruntz, type: str, use_me: WeaponPropertiesFromUseMe) -> None:
        self.gruntz = gruntz
        self.type = type
        self.use_me = use_me

    @staticmethod
    def from_dict(obj: Any) -> 'TheItemsSchema':
        assert isinstance(obj, dict)
        gruntz = WeaponPropertiesFromGruntz.from_dict(obj.get("Gruntz"))
        type = from_str(obj.get("Type"))
        use_me = WeaponPropertiesFromUseMe.from_dict(obj.get("UseMe"))
        return TheItemsSchema(gruntz, type, use_me)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Gruntz"] = to_class(WeaponPropertiesFromGruntz, self.gruntz)
        result["Type"] = from_str(self.type)
        result["UseMe"] = to_class(WeaponPropertiesFromUseMe, self.use_me)
        return result


class AListOfGrunt:
    force: str
    gruntz: Optional[TheGruntzSchema]
    """Filename relative to the json-file"""
    image: str
    name: str
    notes: str
    role: Optional[str]
    use_me: Optional[StatisticsForTheUsemeGame]
    weapons: List[TheItemsSchema]
    desc: Any
    type: Any

    def __init__(self, force: str, gruntz: Optional[TheGruntzSchema], image: str, name: str, notes: str, role: Optional[str], use_me: Optional[StatisticsForTheUsemeGame], weapons: List[TheItemsSchema], desc: Any, type: Any) -> None:
        self.force = force
        self.gruntz = gruntz
        self.image = image
        self.name = name
        self.notes = notes
        self.role = role
        self.use_me = use_me
        self.weapons = weapons
        self.desc = desc
        self.type = type

    @staticmethod
    def from_dict(obj: Any) -> 'AListOfGrunt':
        assert isinstance(obj, dict)
        force = from_str(obj.get("force"))
        gruntz = from_union([TheGruntzSchema.from_dict, from_none], obj.get("Gruntz"))
        image = from_str(obj.get("image"))
        name = from_str(obj.get("name"))
        notes = from_str(obj.get("notes"))
        role = from_union([from_str, from_none], obj.get("role"))
        use_me = from_union([StatisticsForTheUsemeGame.from_dict, from_none], obj.get("UseMe"))
        weapons = from_list(TheItemsSchema.from_dict, obj.get("weapons"))
        desc = obj.get("desc")
        type = obj.get("type")
        return AListOfGrunt(force, gruntz, image, name, notes, role, use_me, weapons, desc, type)

    def to_dict(self) -> dict:
        result: dict = {}
        result["force"] = from_str(self.force)
        result["Gruntz"] = from_union([lambda x: to_class(TheGruntzSchema, x), from_none], self.gruntz)
        result["image"] = from_str(self.image)
        result["name"] = from_str(self.name)
        result["notes"] = from_str(self.notes)
        result["role"] = from_union([from_str, from_none], self.role)
        result["UseMe"] = from_union([lambda x: to_class(StatisticsForTheUsemeGame, x), from_none], self.use_me)
        result["weapons"] = from_list(lambda x: to_class(TheItemsSchema, x), self.weapons)
        result["desc"] = self.desc
        result["type"] = self.type
        return result


class Coordinate:
    grunts: List[AListOfGrunt]

    def __init__(self, grunts: List[AListOfGrunt]) -> None:
        self.grunts = grunts

    @staticmethod
    def from_dict(obj: Any) -> 'Coordinate':
        assert isinstance(obj, dict)
        grunts = from_list(AListOfGrunt.from_dict, obj.get("grunts"))
        return Coordinate(grunts)

    def to_dict(self) -> dict:
        result: dict = {}
        result["grunts"] = from_list(lambda x: to_class(AListOfGrunt, x), self.grunts)
        return result


def coordinate_from_dict(s: Any) -> Coordinate:
    return Coordinate.from_dict(s)


def coordinate_to_dict(x: Coordinate) -> Any:
    return to_class(Coordinate, x)
