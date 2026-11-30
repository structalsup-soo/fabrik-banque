-- MammouthMutantConfig.luau: the Roblox dressing of the Mammouth Mutant (boss).
local TOXIC = Color3.fromRGB(125, 255, 42)
local EYES = Color3.fromRGB(212, 255, 58)
local DUST = Color3.fromRGB(120, 104, 84)

return {
	Fades = {
		Idle = 0.35, Walk = 0.25, Run = 0.18, TurnL = 0.15, TurnR = 0.15,
		Attack = 0.12, Attack2 = 0.15, Special = 0.15, Hit = 0.05, Death = 0.12, Spawn = 0, Enrage = 0.15,
	},
	Loops = { "Idle", "Walk", "Run" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
	Death = { Clip = "Death", ExtinguishAt = 160, Fade = 1.2 },

	-- relief overlay: upload assets/surface_relief.png once, paste its id
	Surface = { Texture = "", PerTile = 8, Density = 3 },
	Outline = { Color = Color3.new(0, 0, 0) },

	Lights = {
		{ Name = "Eyes", Bone = "head", Key = "EY", Color = EYES, Range = 10, Brightness = 1.6, Boost = 2 },
		{ Name = "Cyst", Bone = "cyst.A", Key = "GL", Color = TOXIC, Range = 18, Brightness = 2.2, Boost = 2.5 },
		{ Name = "Tusk", Bone = "tusk.R", Key = "GL", Color = TOXIC, Range = 12, Brightness = 1.6, Boost = 2 },
	},

	Emitters = {
		CystFumes = { Bone = "cyst.A", Key = "GL", On = true, Props = {
			Rate = 5, Lifetime = NumberRange.new(1.2, 2), Speed = NumberRange.new(0.6, 1.4),
			Size = NumberSequence.new(0.5, 1.6), Transparency = NumberSequence.new(0.4, 1),
			Color = ColorSequence.new(TOXIC), Acceleration = Vector3.new(0, 2.5, 0),
		} },
		Drool = { Bone = "jaw", Key = "GM", On = true, Props = {
			Rate = 3, Lifetime = NumberRange.new(0.7, 1), Speed = NumberRange.new(0, 0.5),
			Size = NumberSequence.new(0.25, 0.1), Color = ColorSequence.new(TOXIC),
			Acceleration = Vector3.new(0, -24, 0),
		} },
		-- Attack2: the jet out of the trunk
		Spit = { Bone = "trunk.4", Key = "GL", Props = {
			Rate = 110, Lifetime = NumberRange.new(0.45, 0.6), Speed = NumberRange.new(42, 50),
			Size = NumberSequence.new(0.9, 0.3), SpreadAngle = Vector2.new(5, 5),
			Color = ColorSequence.new(TOXIC), Acceleration = Vector3.new(0, -10, 0),
		} },
		-- Special: the toxic wave when both front feet land
		WaveL = { Bone = "foot.FL", Props = {
			Rate = 0, Lifetime = NumberRange.new(0.5, 0.8), Speed = NumberRange.new(38, 56),
			Size = NumberSequence.new(1.6, 0.2), SpreadAngle = Vector2.new(180, 6),
			Color = ColorSequence.new(TOXIC), Drag = 2,
		} },
		WaveR = { Bone = "foot.FR", Props = {
			Rate = 0, Lifetime = NumberRange.new(0.5, 0.8), Speed = NumberRange.new(38, 56),
			Size = NumberSequence.new(1.6, 0.2), SpreadAngle = Vector2.new(180, 6),
			Color = ColorSequence.new(TOXIC), Drag = 2,
		} },
		DustL = { Bone = "foot.FL", Props = {
			Rate = 0, Lifetime = NumberRange.new(0.5, 0.9), Speed = NumberRange.new(4, 10),
			Size = NumberSequence.new(1.2, 2.6), Transparency = NumberSequence.new(0.3, 1),
			SpreadAngle = Vector2.new(180, 30), Color = ColorSequence.new(DUST),
			LightEmission = 0, LightInfluence = 1,
		} },
		DustR = { Bone = "foot.FR", Props = {
			Rate = 0, Lifetime = NumberRange.new(0.5, 0.9), Speed = NumberRange.new(4, 10),
			Size = NumberSequence.new(1.2, 2.6), Transparency = NumberSequence.new(0.3, 1),
			SpreadAngle = Vector2.new(180, 30), Color = ColorSequence.new(DUST),
			LightEmission = 0, LightInfluence = 1,
		} },
		-- the crystal tusk snapping
		Shards = { Bone = "tusk.R", Key = "GL", Props = {
			Rate = 0, Lifetime = NumberRange.new(0.5, 0.9), Speed = NumberRange.new(14, 26),
			Size = NumberSequence.new(0.5, 0), SpreadAngle = Vector2.new(180, 180),
			Color = ColorSequence.new(TOXIC), Acceleration = Vector3.new(0, -50, 0),
		} },
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Attack = { [43] = { "DustL", 14 } },
		Special = { [96] = { "WaveL", 50 }, [97] = { "WaveR", 50 }, [98] = { "DustL", 20 } },
		Enrage = { [27] = { "DustL", 14 }, [51] = { "DustR", 14 } },
		Hit = { [3] = { "Shards", 8 } },
		Death = { [142] = { "Shards", 40 }, [143] = { "DustL", 24 }, [144] = { "DustR", 24 } },
		Spawn = { [10] = { "DustL", 14 }, [40] = { "DustR", 14 }, [84] = { "DustL", 18 }, [96] = { "DustR", 18 } },
	},
	-- clip -> emitter -> { first, last }. "Overdrive" boosts the lights that declare a Boost
	Windows = {
		Attack2 = { Spit = { 40, 70 }, Overdrive = { 30, 72 } },
		Special = { Overdrive = { 30, 106 } },
		Enrage = { Overdrive = { 52, 110 } },
		Spawn = { Overdrive = { 150, 190 } },
	},
}
