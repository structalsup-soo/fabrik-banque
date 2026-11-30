-- GateGuardianConfig.luau: Roblox dressing for the Gate Guardian
local EMBER = Color3.fromRGB(255, 120, 40)
local GOLD = Color3.fromRGB(210, 169, 58)
return {
    Fades = { Idle = 0.3, Walk = 0.2, Run = 0.14, TurnL = 0.15, TurnR = 0.15, Attack = 0.1, Attack2 = 0.1,
        Hit = 0.05, Death = 0.12, Special = 0.12, Spawn = 0.1 },
    Loops = { "Idle", "Walk", "Run" },
    Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
    Death = { Clip = "Death", ExtinguishAt = 70, Fade = 0.8 },

    Surface = { Texture = "", PerTile = 8, Density = 3 },

    Lights = {
        { Name = "Visor", Bone = "head", Key = "EY", Color = EMBER, Range = 10, Brightness = 1.6, Boost = 2 },
    },

    Emitters = {
        VisorEmbers = { Bone = "head", Key = "EY", On = true, Props = {
            Rate = 3, Lifetime = NumberRange.new(0.5, 1.0), Speed = NumberRange.new(0.4, 1.0),
            Size = NumberSequence.new(0.15, 0), Color = ColorSequence.new(EMBER),
            Acceleration = Vector3.new(0, 2, 0),
        } },
        Shockwave = { Bone = "shield", Offset = Vector3.new(0, 0, -1), Props = {
            Rate = 110, Lifetime = NumberRange.new(0.4, 0.6), Speed = NumberRange.new(30, 38),
            Size = NumberSequence.new(0.7, 0.2), SpreadAngle = Vector2.new(4, 4),
            Color = ColorSequence.new(GOLD),
        } },
        Sparks = { Bone = "halberd", Props = {
            Rate = 60, Lifetime = NumberRange.new(0.2, 0.4), Speed = NumberRange.new(8, 14),
            Size = NumberSequence.new(0.25, 0), SpreadAngle = Vector2.new(180, 180),
            Color = ColorSequence.new(GOLD),
        } },
    },

    Shots = { Hit = { [2] = { "Sparks", 14 } } },
    Windows = {
        Attack2 = { Shockwave = { 34, 54 } },
        Special = { Sparks = { 52, 68 } },
    },
}
