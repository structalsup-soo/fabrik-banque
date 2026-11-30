-- ReineSqueletteConfig.luau
local ICE = Color3.fromRGB(127, 233, 255)
local HEART = Color3.fromRGB(57, 198, 255)
local BONE = Color3.fromRGB(217, 240, 255)
return {
    Fades = { Idle = 0.25, Walk = 0.15, Run = 0.1, TurnL = 0.1, TurnR = 0.1, Attack = 0.08, Attack2 = 0.1,
        Special = 0.12, Hit = 0.05, Death = 0.1, Spawn = 0 },
    Loops = { "Idle", "Walk", "Run" },
    Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
    Death = { Clip = "Death", ExtinguishAt = 100, Fade = 1.2 },

    -- relief overlay: upload assets/surface_relief.png once, paste its id
    Surface = { Texture = "", PerTile = 8, Density = 3 },
    Outline = { Color = Color3.fromRGB(8, 14, 60) },

    Lights = {
        -- her two eyes, and the heart behind the ribs: it flares while the cage is open
        { Name = "Eyes", Bone = "skull", Key = "GL", Color = ICE, Range = 12, Brightness = 1.8 },
        { Name = "Heart", Bone = "spine", Key = "GH", Color = HEART, Range = 14, Brightness = 1.6, Boost = 2.5,
          Blink = { Period = 54, On = 40, Low = 0.55 } },
    },

    Emitters = {
        -- a cold breath out of the heart, all the time
        HeartMist = { Bone = "spine", Key = "GH", On = true, Props = {
            Rate = 5, Lifetime = NumberRange.new(0.8, 1.4), Speed = NumberRange.new(0.4, 1),
            Size = NumberSequence.new(0.5, 0), Color = ColorSequence.new(HEART),
            Acceleration = Vector3.new(0, 2, 0),
        } },
        -- the scream: a flat ring thrown out from the open rib cage
        Scream = { Bone = "root", Props = {
            Rate = 70, Lifetime = NumberRange.new(0.45, 0.7), Speed = NumberRange.new(20, 26),
            Size = NumberSequence.new(0.9, 0.2), SpreadAngle = Vector2.new(180, 4),
            Color = ColorSequence.new(HEART, ICE),
        } },
        -- what the thrown skull leaves behind it
        SkullWake = { Bone = "skull", Props = {
            Rate = 40, Lifetime = NumberRange.new(0.25, 0.4), Speed = NumberRange.new(0, 1),
            Size = NumberSequence.new(0.8, 0), Color = ColorSequence.new(ICE),
        } },
        -- splinters of bone
        Shards = { Bone = "spine", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.4, 0.8), Speed = NumberRange.new(8, 16),
            Size = NumberSequence.new(0.3, 0.1), SpreadAngle = Vector2.new(180, 180),
            Color = ColorSequence.new(BONE), Acceleration = Vector3.new(0, -40, 0),
        } },
    },

    Trails = {
        ClawL = { Bone = "handL", Key = "TE", Props = { Lifetime = 0.2, Color = ColorSequence.new(ICE) } },
        ClawR = { Bone = "handR", Key = "TE", Props = { Lifetime = 0.2, Color = ColorSequence.new(ICE) } },
    },

    Shots = {
        Hit = { [3] = { "Shards", 10 } },
        Death = { [50] = { "Shards", 30 }, [94] = { "Shards", 20 } },   -- the waist breaks, the trunk lands
        Spawn = { [81] = { "Shards", 16 }, [166] = { "Shards", 8 } },   -- the trunk lands, the skull locks
    },
    Windows = {
        Attack = { ClawL = { 22, 38 }, ClawR = { 22, 38 } },
        Attack2 = { SkullWake = { 30, 80 } },
        Special = { Scream = { 70, 110 }, Overdrive = { 60, 112 } },
    },
}
