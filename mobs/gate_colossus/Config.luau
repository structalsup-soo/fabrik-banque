-- GateColossusConfig.luau
local FIRE = Color3.fromRGB(255, 100, 24)
local RUNE = Color3.fromRGB(255, 177, 58)
return {
    Fades = { Idle = 0.3, Walk = 0.2, Run = 0.14, Attack = 0.1, Attack2 = 0.1, Special = 0.15, Hit = 0.05, Death = 0.12, Spawn = 0.1 },
    Loops = { "Idle", "Walk", "Run" },
    Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
    Death = { Clip = "Death", ExtinguishAt = 60, Fade = 0.8 },

    -- relief overlay: upload assets/surface_relief.png once, paste its id
    Surface = { Texture = "", PerTile = 8, Density = 3 },

    Lights = {
        -- the visor's two eyes and the lit bar of the chest sigil; they go out when it dies
        { Name = "Visor", Bone = "head", Key = "GE", Color = FIRE, Range = 10, Brightness = 1.6 },
        { Name = "Sigil", Bone = "spine", Key = "GC", Color = RUNE, Range = 9, Brightness = 1.2 },
    },

    Emitters = {
        -- a flat ring of fire from the visor, while the Special is open
        Ring = { Bone = "root", Props = {
            Rate = 40, Lifetime = NumberRange.new(0.5, 0.8), Speed = NumberRange.new(6, 10),
            Size = NumberSequence.new(0.5, 0.1), SpreadAngle = Vector2.new(180, 180),
            Color = ColorSequence.new(FIRE),
        } },
        -- sparks off the halberd's blade when it bites a hit
        Sparks = { Bone = "pole", Offset = Vector3.new(0, -0.4, 0), Props = {
            Rate = 0, Lifetime = NumberRange.new(0.2, 0.35), Speed = NumberRange.new(6, 10),
            Size = NumberSequence.new(0.15, 0), Color = ColorSequence.new(RUNE),
        } },
    },

    Shots = { Hit = { [3] = { "Sparks", 8 } } },
    Windows = {
        Special = { Ring = { 70, 110 } },
    },
}
