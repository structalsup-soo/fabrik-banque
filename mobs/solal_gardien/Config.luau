-- SolalGardienConfig.luau
-- Solal, le Gardien Rieur: a PNJ who never strikes first. A handful of colours: his sun, a hot orange,
-- a deep amber behind them for lit maps, the dull dust of the ground, and the pink of his heart.
local SUN = Color3.fromRGB(255, 242, 160)
local HOT = Color3.fromRGB(255, 154, 60)
local DEEP = Color3.fromRGB(120, 60, 10)
local DUST = Color3.fromRGB(196, 178, 150)
local HEART = Color3.fromRGB(255, 111, 165)
local BIRD = Color3.fromRGB(63, 169, 245)
local POP = NumberSequence.new({
    NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.1, 1), NumberSequenceKeypoint.new(1, 0),
})
return {
    Fades = { Idle = 0.25, Idle2 = 0.25, Talk = 0.25, Wave = 0.15, Work = 0.25, Walk = 0.15, Run = 0.1,
              TurnL = 0.1, TurnR = 0.1, Attack = 0.1, Attack2 = 0.1, Special = 0.12, Hit = 0.05,
              Death = 0.1, Spawn = 0 },
    -- Idle2 and Wave are played once, now and then (mob:Cast("Idle2")); Talk and Work loop while he is at it
    Loops = { "Idle", "Walk", "Run", "Talk", "Work" },
    Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
    -- he is only knocked silly: the sun on the shield dims once he is lying down
    Death = { Clip = "Death", ExtinguishAt = 132, Fade = 1.5 },

    -- relief overlay: upload assets/surface_relief.png once, paste its id
    Surface = { Texture = "", PerTile = 8, Density = 3 },

    Lights = {
        -- the sun's face on the shield: the light he carries; it swells before the Special
        { Name = "Sun", Bone = "shield", Key = "SG", Color = SUN, Range = 14, Brightness = 1.8, Boost = 2.5 },
        -- the heart on his belt, beating slowly
        { Name = "Heart", Bone = "hips", Key = "HG", Color = HEART, Range = 6, Brightness = 1.0,
          Blink = { Period = 60, On = 40, Low = 0.5 } },
    },

    Emitters = {
        -- at rest: a few motes of light drifting up off the sun
        SunMotes = { Bone = "shield", Key = "SG", On = true, Props = {
            Rate = 4, Lifetime = NumberRange.new(0.9, 1.6), Speed = NumberRange.new(0.4, 1.0),
            Size = NumberSequence.new(0.22, 0), Color = ColorSequence.new(SUN, HOT),
            SpreadAngle = Vector2.new(40, 40), Acceleration = Vector3.new(0, 2.5, 0),
        } },

        -- Attack: the shield coming up. A flash, sparks that brake, dust kicked up, with a dark twin behind
        BashFlash = { Bone = "shield", Key = "SG", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.06, 0.12), Speed = NumberRange.new(0, 0),
            Size = NumberSequence.new(5, 0.5), Color = ColorSequence.new(SUN), Brightness = 3,
        } },
        BashDark = { Bone = "shield", Key = "SG", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.1, 0.16), Speed = NumberRange.new(0, 0),
            Size = NumberSequence.new(6, 1), Color = ColorSequence.new(DEEP), LightEmission = 0,
            Transparency = NumberSequence.new(0.3, 1),
        } },
        BashSparks = { Bone = "shield", Key = "SG", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.25, 0.45), Speed = NumberRange.new(45, 65), Drag = 14,
            Size = POP, Color = ColorSequence.new(SUN, HOT), SpreadAngle = Vector2.new(70, 70),
        } },
        BashDust = { Bone = "root", Offset = Vector3.new(0, 0.3, -3), Props = {
            Rate = 0, Lifetime = NumberRange.new(1.0, 2.0), Speed = NumberRange.new(3, 7), Drag = 3,
            Size = NumberSequence.new(1.2, 3), Color = ColorSequence.new(DUST), LightEmission = 0,
            Transparency = NumberSequence.new(0.5, 1), SpreadAngle = Vector2.new(60, 60),
            Acceleration = Vector3.new(0, 1.5, 0),
        } },

        -- Attack2: "OUST !" — a breath that leaves his mouth in a line, bright streaks on a dull wind
        OustWind = { Bone = "head", Offset = Vector3.new(0, 0.4, -1.2), Props = {
            Rate = 70, Lifetime = NumberRange.new(0.35, 0.5), Speed = NumberRange.new(36, 44),
            Size = NumberSequence.new(0.8, 2.4), Color = ColorSequence.new(DUST), LightEmission = 0,
            Transparency = NumberSequence.new(0.55, 1), SpreadAngle = Vector2.new(7, 7),
        } },
        OustStreaks = { Bone = "head", Offset = Vector3.new(0, 0.4, -1.2), Props = {
            Rate = 40, Lifetime = NumberRange.new(0.3, 0.45), Speed = NumberRange.new(40, 50),
            Size = NumberSequence.new(0.35, 0), Color = ColorSequence.new(SUN, HOT),
            SpreadAngle = Vector2.new(6, 6), Squash = NumberSequence.new(2.5),
        } },

        -- Special: light is drawn into the sun while he is in the air, then the ring, the stars, the dust
        DomeGather = { Bone = "shield", Key = "SG", Props = {
            Rate = 50, Lifetime = NumberRange.new(0.3, 0.4), Speed = NumberRange.new(-14, -10),
            Size = NumberSequence.new(0, 0.4), Color = ColorSequence.new(HOT, SUN),
            SpreadAngle = Vector2.new(180, 180), Shape = Enum.ParticleEmitterShape.Sphere,
        } },
        DomeFlash = { Bone = "root", Offset = Vector3.new(0, 1, -1.5), Props = {
            Rate = 0, Lifetime = NumberRange.new(0.08, 0.14), Speed = NumberRange.new(0, 0),
            Size = NumberSequence.new(14, 2), Color = ColorSequence.new(SUN), Brightness = 3,
        } },
        DomeDark = { Bone = "root", Offset = Vector3.new(0, 1, -1.5), Props = {
            Rate = 0, Lifetime = NumberRange.new(0.14, 0.2), Speed = NumberRange.new(0, 0),
            Size = NumberSequence.new(16, 4), Color = ColorSequence.new(DEEP), LightEmission = 0,
            Transparency = NumberSequence.new(0.35, 1),
        } },
        DomeStars = { Bone = "root", Offset = Vector3.new(0, 0.5, -1.5), Props = {
            Rate = 0, Lifetime = NumberRange.new(0.4, 0.8), Speed = NumberRange.new(50, 70), Drag = 13,
            Size = POP, Color = ColorSequence.new(SUN, HOT), SpreadAngle = Vector2.new(180, 25),
            Acceleration = Vector3.new(0, -16, 0),
        } },
        DomeDust = { Bone = "root", Offset = Vector3.new(0, 0.3, -1.5), Props = {
            Rate = 0, Lifetime = NumberRange.new(1.5, 2.8), Speed = NumberRange.new(10, 18), Drag = 5,
            Size = NumberSequence.new(1.5, 4.5), Color = ColorSequence.new(DUST), LightEmission = 0,
            Transparency = NumberSequence.new(0.5, 1), SpreadAngle = Vector2.new(180, 12),
        } },

        -- Hit: the bird leaves a few blue feathers behind, the tunic a puff of dust
        Feathers = { Bone = "bird", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.9, 1.5), Speed = NumberRange.new(3, 7), Drag = 4,
            Size = NumberSequence.new(0.3, 0.1), Color = ColorSequence.new(BIRD), LightEmission = 0.2,
            Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-180, 180),
            SpreadAngle = Vector2.new(180, 180), Acceleration = Vector3.new(0, -5, 0),
        } },
        Puff = { Bone = "chest", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.4, 0.8), Speed = NumberRange.new(4, 9), Drag = 6,
            Size = NumberSequence.new(0.6, 1.8), Color = ColorSequence.new(DUST), LightEmission = 0,
            Transparency = NumberSequence.new(0.5, 1), SpreadAngle = Vector2.new(180, 180),
        } },

        -- Death: stars going round his head while he spins and sits; dust when he sits, and when he lies back
        Dizzy = { Bone = "head", Offset = Vector3.new(0, 2.6, 0), Props = {
            Rate = 10, Lifetime = NumberRange.new(0.5, 0.8), Speed = NumberRange.new(5, 7), Drag = 2,
            Size = POP, Color = ColorSequence.new(SUN, HOT), SpreadAngle = Vector2.new(180, 6),
        } },
        SitDust = { Bone = "root", Offset = Vector3.new(0, 0.3, 1.2), Props = {
            Rate = 0, Lifetime = NumberRange.new(1.0, 2.0), Speed = NumberRange.new(5, 10), Drag = 5,
            Size = NumberSequence.new(1, 3.2), Color = ColorSequence.new(DUST), LightEmission = 0,
            Transparency = NumberSequence.new(0.5, 1), SpreadAngle = Vector2.new(180, 14),
        } },

        -- Spawn: a burst of stars from behind the shield when he pops up, a heart or two for good measure
        Tada = { Bone = "chest", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.4, 0.7), Speed = NumberRange.new(40, 60), Drag = 13,
            Size = POP, Color = ColorSequence.new(SUN, HOT), SpreadAngle = Vector2.new(180, 180),
        } },
        Hearts = { Bone = "hips", Key = "HG", Props = {
            Rate = 0, Lifetime = NumberRange.new(0.9, 1.4), Speed = NumberRange.new(3, 6), Drag = 2,
            Size = NumberSequence.new(0.45, 0), Color = ColorSequence.new(HEART),
            SpreadAngle = Vector2.new(50, 50), Acceleration = Vector3.new(0, 4, 0),
        } },
    },

    -- clip -> frame -> { emitter, count }: layers leave a few frames apart
    Shots = {
        Attack = { [37] = { "BashFlash", 1 }, [38] = { "BashDark", 1 }, [39] = { "BashSparks", 18 }, [42] = { "BashDust", 8 } },
        Special = { [74] = { "DomeFlash", 1 }, [75] = { "DomeDark", 1 }, [76] = { "DomeStars", 36 }, [79] = { "DomeDust", 22 } },
        Hit = { [2] = { "Puff", 8 }, [4] = { "Feathers", 6 } },
        Death = { [72] = { "SitDust", 12 }, [132] = { "SitDust", 8 }, [84] = { "Hearts", 3 } },
        Spawn = { [74] = { "Tada", 26 }, [80] = { "Hearts", 5 }, [90] = { "Hearts", 3 } },
        Wave = { [20] = { "Hearts", 2 } },
    },
    -- clip -> emitter -> { first, last }
    Windows = {
        Attack2 = { OustWind = { 44, 62 }, OustStreaks = { 44, 60 } },
        Special = { DomeGather = { 46, 72 }, Overdrive = { 46, 90 } },
        Death = { Dizzy = { 6, 104 } },
    },
}
