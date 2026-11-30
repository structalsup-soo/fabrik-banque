-- DragonPrismeConfig.luau
local PINK = Color3.fromRGB(255, 95, 200)
local HOT = Color3.fromRGB(255, 157, 240)
local DEEP = Color3.fromRGB(98, 38, 179)
local GOLD = Color3.fromRGB(255, 227, 107)
local AQUA = Color3.fromRGB(168, 255, 244)
local DUST = Color3.fromRGB(150, 140, 160)
local RAINBOW = ColorSequence.new({
    ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 59, 78)),
    ColorSequenceKeypoint.new(0.2, Color3.fromRGB(255, 217, 46)),
    ColorSequenceKeypoint.new(0.4, Color3.fromRGB(63, 214, 90)),
    ColorSequenceKeypoint.new(0.6, Color3.fromRGB(34, 211, 230)),
    ColorSequenceKeypoint.new(0.8, Color3.fromRGB(58, 107, 255)),
    ColorSequenceKeypoint.new(1, Color3.fromRGB(160, 77, 255)),
})
local POP = NumberSequence.new({
    NumberSequenceKeypoint.new(0, 0),
    NumberSequenceKeypoint.new(0.1, 1),
    NumberSequenceKeypoint.new(1, 0),
})
return {
    Fades = { Idle = 0.25, Walk = 0.14, Run = 0.1, TurnL = 0.1, TurnR = 0.1, Attack = 0.06, Attack2 = 0.1,
        Special = 0.1, Hit = 0.05, Death = 0.1, Spawn = 0 },
    Loops = { "Idle", "Walk", "Run" },
    Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
    Death = { Clip = "Death", ExtinguishAt = 190, Fade = 1.4 },   -- the lights go out once the ring has landed

    -- relief overlay: upload the "ecailles" texture once (make_surface_texture.py --style ecailles), paste its id
    Surface = { Texture = "", PerTile = 8, Density = 3 },
    Outline = { Color = Color3.fromRGB(26, 11, 46) },

    Lights = {
        { Name = "Eyes", Bone = "head", Key = "GE", Color = Color3.fromRGB(255, 246, 160), Range = 12, Brightness = 1.6 },
        -- the heart in the chest: it swells before the breath and the dive
        { Name = "Heart", Bone = "chest", Key = "GC", Color = HOT, Range = 16, Brightness = 1.8, Boost = 2.6,
          Blink = { Period = 60, On = 44, Low = 0.6 } },
        { Name = "Ring", Bone = "halo", Key = "GH", Color = AQUA, Range = 18, Brightness = 1.4, Boost = 2 },
    },

    Emitters = {
        -- motes of colour that drift off the ring, all the time
        RingMotes = { Bone = "halo", On = true, Props = {
            Rate = 8, Lifetime = NumberRange.new(0.8, 1.4), Speed = NumberRange.new(0.5, 1.5),
            Size = NumberSequence.new(0.35, 0), Color = RAINBOW, SpreadAngle = Vector2.new(180, 180),
            Acceleration = Vector3.new(0, 1.5, 0),
        } },
        -- the breath: a hot rainbow jet, and a deep twin behind it so it holds on a lit map
        Breath = { Bone = "jaw", Offset = Vector3.new(0, 0, -2), Props = {
            Rate = 110, Lifetime = NumberRange.new(0.5, 0.65), Speed = NumberRange.new(66, 78),
            Size = NumberSequence.new(0.9, 2.6), SpreadAngle = Vector2.new(5, 5), Color = RAINBOW,
        } },
        BreathDeep = { Bone = "jaw", Offset = Vector3.new(0, 0, -2), Props = {
            Rate = 45, Lifetime = NumberRange.new(0.5, 0.65), Speed = NumberRange.new(60, 70),
            Size = NumberSequence.new(1.4, 3.4), SpreadAngle = Vector2.new(6, 6),
            Color = ColorSequence.new(DEEP), LightEmission = 0, Transparency = NumberSequence.new(0.4, 1),
        } },
        -- what gathers in the chest before the breath and before the dive
        Gather = { Bone = "chest", Key = "GC", Props = {
            Rate = 40, Lifetime = NumberRange.new(0.3, 0.45), Speed = NumberRange.new(-14, -9),
            Size = NumberSequence.new(0.5, 0.1), SpreadAngle = Vector2.new(180, 180), Color = RAINBOW,
        } },
        -- the shockwave: a flat ring of colour, thin white stars, rubble thrown up, dust that stays
        Wave = { Bone = "root", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.5, 0.7), Speed = NumberRange.new(34, 40), Drag = 2,
            Size = NumberSequence.new(1.6, 0.3), SpreadAngle = Vector2.new(180, 3), Color = RAINBOW,
        } },
        Flash = { Bone = "root", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.06, 0.1), Speed = NumberRange.new(0, 0),
            Size = NumberSequence.new(14, 0), Color = ColorSequence.new(HOT),
        } },
        Stars = { Bone = "root", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.25, 0.5), Speed = NumberRange.new(45, 70), Drag = 14,
            Size = POP, SpreadAngle = Vector2.new(180, 60), Color = ColorSequence.new(GOLD, PINK),
        } },
        Rubble = { Bone = "root", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.5, 1.1), Speed = NumberRange.new(18, 30),
            Size = NumberSequence.new(0.5, 0.2), SpreadAngle = Vector2.new(180, 50),
            Color = ColorSequence.new(DUST), LightEmission = 0, Acceleration = Vector3.new(0, -24, 0),
        } },
        Dust = { Bone = "root", Props = {
            Rate = 0, Lifetime = NumberRange.new(1.2, 2.4), Speed = NumberRange.new(3, 8), Drag = 3,
            Size = NumberSequence.new(2, 5), SpreadAngle = Vector2.new(180, 20),
            Color = ColorSequence.new(DUST), LightEmission = 0, Transparency = NumberSequence.new(0.5, 1),
        } },
        -- scales knocked off it, in its own colours
        Scales = { Bone = "chest", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.4, 0.8), Speed = NumberRange.new(10, 18),
            Size = NumberSequence.new(0.35, 0.1), SpreadAngle = Vector2.new(180, 180), Color = RAINBOW,
            Acceleration = Vector3.new(0, -30, 0),
        } },
        -- what the wings leave in the air on the way down the spiral
        WingWake = { Bone = "chest", Props = {
            Rate = 30, Lifetime = NumberRange.new(0.4, 0.7), Speed = NumberRange.new(0, 1),
            Size = NumberSequence.new(1.2, 0), Color = RAINBOW,
        } },
        -- the ring's crystals ringing on the ground
        Chime = { Bone = "halo", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.3, 0.6), Speed = NumberRange.new(8, 14), Drag = 8,
            Size = POP, SpreadAngle = Vector2.new(180, 180), Color = ColorSequence.new(AQUA, GOLD),
        } },
    },

    Trails = {
        -- the bite: one thin hot line and one wide soft one behind the snout
        BiteHot = { Bone = "head", Key = "TE", Props = { Lifetime = 0.1, Color = ColorSequence.new(HOT),
            WidthScale = NumberSequence.new(1, 0) } },
        BiteSoft = { Bone = "jaw", Key = "R2", Props = { Lifetime = 0.3, Color = RAINBOW,
            WidthScale = NumberSequence.new(1, 0), Transparency = NumberSequence.new(0.3, 1) } },
        TailFan = { Bone = "tail5", Key = "GM", Props = { Lifetime = 0.25, Color = ColorSequence.new(PINK, DEEP),
            WidthScale = NumberSequence.new(1, 0) } },
    },

    Shots = {
        Attack = { [28] = { "Stars", 10 }, [30] = { "Dust", 4 } },                    -- the jaws shut on the ground
        Special = { [36] = { "Dust", 8 },                                             -- the wingbeat that lifts it
            [93] = { "Flash", 1 }, [94] = { "Wave", 60 }, [95] = { "Stars", 26 },
            [97] = { "Rubble", 24 }, [99] = { "Dust", 14 } },
        Hit = { [3] = { "Scales", 12 }, [5] = { "Stars", 6 } },
        Death = { [58] = { "Scales", 10 }, [80] = { "Scales", 10 },                   -- each wing lets go
            [122] = { "Rubble", 20 }, [124] = { "Dust", 16 },                         -- the body lands
            [140] = { "Dust", 6 },                                                    -- the head
            [182] = { "Chime", 24 }, [183] = { "Flash", 1 }, [185] = { "Stars", 20 } }, -- the ring
        Spawn = { [104] = { "Rubble", 12 }, [106] = { "Dust", 14 },                   -- it lands
            [138] = { "Wave", 30 }, [140] = { "Stars", 16 } },                        -- the roar
    },
    Windows = {
        Attack = { BiteHot = { 21, 32 }, BiteSoft = { 21, 34 } },
        Attack2 = { Gather = { 10, 40 }, Breath = { 44, 84 }, BreathDeep = { 44, 84 }, Overdrive = { 10, 86 } },
        Special = { Gather = { 60, 88 }, Overdrive = { 60, 108 }, TailFan = { 36, 96 } },
        Spawn = { WingWake = { 0, 100 }, TailFan = { 0, 104 }, Overdrive = { 130, 172 } },
        TurnL = { TailFan = { 2, 26 } },
        TurnR = { TailFan = { 2, 26 } },
    },
}
