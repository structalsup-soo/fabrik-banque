-- CoatMutantConfig — how the Mutant au Manteau is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second.

local EMBER = Color3.fromRGB(255, 58, 34)
local EMBER_DEEP = Color3.fromRGB(106, 20, 36)
local BONE = Color3.fromRGB(232, 226, 204)

return {
	Fades = {
		Idle = 0.3,
		Walk = 0.2,
		Run = 0.14,
		TurnL = 0.16,
		TurnR = 0.16,
		Attack = 0.1,
		Attack2 = 0.1,
		Hit = 0.05,
		Death = 0.12,
		Special = 0.14,
		Spawn = 0,
	},
	Loops = { "Idle", "Walk", "Run" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
	Death = { Clip = "Death", ExtinguishAt = 70, Fade = 0.9 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	Lights = {
		{ Name = "Eyes", Bone = "head", Key = "GL", Color = EMBER, Range = 11, Brightness = 2.0, Boost = 2.4 },
		{
			Name = "Core",
			Bone = "chest",
			Key = "GL",
			Color = EMBER,
			Range = 9,
			Brightness = 1.4,
			Boost = 2.0,
			Blink = { Period = 70, On = 45, Low = 0.35 },
		},
	},

	Emitters = {
		-- always on
		CoreEmbers = {
			Bone = "chest",
			Key = "GL",
			On = true,
			Props = {
				Rate = 5,
				Lifetime = NumberRange.new(0.6, 1.2),
				Speed = NumberRange.new(0.4, 1.0),
				Size = NumberSequence.new(0.16, 0),
				Color = ColorSequence.new(EMBER, EMBER_DEEP),
				Acceleration = Vector3.new(0, 3, 0),
				SpreadAngle = Vector2.new(35, 35),
				Transparency = NumberSequence.new(0.2, 1),
			},
		},
		Drool = {
			Bone = "jaw",
			On = true,
			Props = {
				Rate = 4,
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(0.2, 0.5),
				Size = NumberSequence.new(0.14, 0.05),
				Color = ColorSequence.new(EMBER_DEEP),
				Acceleration = Vector3.new(0, -18, 0),
				LightEmission = 0.1,
				Transparency = NumberSequence.new(0.1, 0.7),
			},
		},

		-- the great claw: flecks torn off the air while the arc is live
		Slash = {
			Bone = "fingR",
			Props = {
				Rate = 90,
				Lifetime = NumberRange.new(0.2, 0.4),
				Speed = NumberRange.new(6, 14),
				Size = NumberSequence.new(0.35, 0),
				Color = ColorSequence.new(BONE, EMBER),
				SpreadAngle = Vector2.new(40, 40),
				Transparency = NumberSequence.new(0.1, 1),
			},
		},
		Stab = {
			Bone = "fingL",
			Props = {
				Rate = 70,
				Lifetime = NumberRange.new(0.2, 0.4),
				Speed = NumberRange.new(8, 16),
				Size = NumberSequence.new(0.28, 0),
				Color = ColorSequence.new(BONE, EMBER),
				SpreadAngle = Vector2.new(20, 20),
				Transparency = NumberSequence.new(0.1, 1),
			},
		},
		Howl = {
			Bone = "head",
			Key = "GL",
			Props = {
				Lifetime = NumberRange.new(0.5, 1.1),
				Speed = NumberRange.new(22, 32),
				Size = NumberSequence.new(0.6, 0),
				Color = ColorSequence.new(EMBER, EMBER_DEEP),
				SpreadAngle = Vector2.new(180, 180),
				Drag = 1.5,
			},
		},
		Gore = {
			Bone = "chest",
			Props = {
				Lifetime = NumberRange.new(0.4, 0.8),
				Speed = NumberRange.new(7, 12),
				Size = NumberSequence.new(0.28, 0.08),
				Color = ColorSequence.new(EMBER_DEEP, EMBER),
				SpreadAngle = Vector2.new(80, 80),
				Acceleration = Vector3.new(0, -20, 0),
				Drag = 1.5,
				Transparency = NumberSequence.new(0, 1),
			},
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Hit = { [3] = { "Gore", 20 } },
		Death = { [10] = { "Gore", 30 } },
		Special = { [86] = { "Howl", 90 } },
		Spawn = { [70] = { "Howl", 40 } },
	},

	-- clip -> emitter -> { first, last }. "Overdrive" is MobKit's own: it boosts lights that declare a Boost
	Windows = {
		Attack = { Slash = { 30, 44 }, Overdrive = { 24, 46 } },
		Attack2 = { Stab = { 30, 42 }, Overdrive = { 24, 44 } },
		Special = { Overdrive = { 60, 110 } },
	},
}
