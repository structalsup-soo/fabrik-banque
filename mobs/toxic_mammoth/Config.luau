-- ToxicMammothConfig — how MAMMUTOX is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second.

local TOXIC = Color3.fromRGB(141, 255, 42)
local TOXIC_DEEP = Color3.fromRGB(47, 116, 23)
local DUST = Color3.fromRGB(150, 132, 112)

return {
	Fades = {
		Idle = 0.35,
		Walk = 0.25,
		Run = 0.16,
		TurnL = 0.2,
		TurnR = 0.2,
		Attack = 0.12,
		Attack2 = 0.12,
		Attack3 = 0.14,
		Hit = 0.05,
		Death = 0.12,
		Special = 0.15,
		Spawn = 0,
	},
	Loops = { "Idle", "Walk", "Run" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
	Death = { Clip = "Death", ExtinguishAt = 180, Fade = 1.2 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	-- a boss: it can afford its outline
	Outline = { Color = Color3.fromRGB(20, 60, 8) },

	Lights = {
		{ Name = "Sac", Bone = "sac", Key = "GL", Color = TOXIC, Range = 22, Brightness = 3, Boost = 2.4 },
		{ Name = "Core", Bone = "body", Key = "GL", Color = TOXIC, Range = 16, Brightness = 2.2, Boost = 2 },
		{ Name = "Eyes", Bone = "head", Key = "GL", Color = TOXIC, Range = 10, Brightness = 1.6, Boost = 2.4 },
	},

	Emitters = {
		-- always on
		SacFumes = {
			Bone = "sac",
			Key = "GL",
			On = true,
			Props = {
				Rate = 8,
				Lifetime = NumberRange.new(1, 2),
				Speed = NumberRange.new(0.8, 2),
				Size = NumberSequence.new(0.35, 0),
				Color = ColorSequence.new(TOXIC),
				SpreadAngle = Vector2.new(30, 30),
				Acceleration = Vector3.new(0, 4, 0),
				Transparency = NumberSequence.new(0.3, 1),
			},
		},
		CoreLeak = {
			Bone = "body",
			Key = "GL",
			On = true,
			Props = {
				Rate = 6,
				Lifetime = NumberRange.new(0.6, 1.2),
				Speed = NumberRange.new(0.5, 1.5),
				Size = NumberSequence.new(0.3, 0.1),
				Color = ColorSequence.new(TOXIC, TOXIC_DEEP),
				SpreadAngle = Vector2.new(40, 40),
				Acceleration = Vector3.new(0, -20, 0),
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.7),
			},
		},
		Drool = {
			Bone = "jaw",
			Offset = Vector3.new(0, -1.2, -2.6),
			On = true,
			Props = {
				Rate = 3,
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(0.2, 0.8),
				Size = NumberSequence.new(0.22, 0.08),
				Color = ColorSequence.new(TOXIC),
				SpreadAngle = Vector2.new(20, 20),
				Acceleration = Vector3.new(0, -24, 0),
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.7),
			},
		},

		-- held open by Windows
		ToxicJet = { -- Attack3: the attachment sits at the tip of the trunk and points out of it
			Bone = "trunk4",
			Offset = Vector3.new(0, -2.2, 0),
			Orientation = Vector3.new(180, 0, 0),
			Props = {
				Rate = 160,
				Lifetime = NumberRange.new(0.4, 0.55),
				Speed = NumberRange.new(52, 62),
				Size = NumberSequence.new(0.7, 0.3),
				Color = ColorSequence.new(TOXIC, TOXIC_DEEP),
				SpreadAngle = Vector2.new(4, 4),
				Drag = 0.3,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
		Inhale = { -- the sac swells before the jet and before the stomp
			Bone = "sac",
			Key = "GL",
			Props = {
				Rate = 50,
				Lifetime = NumberRange.new(0.3, 0.3),
				Speed = NumberRange.new(-14, -14),
				Size = NumberSequence.new(0.4, 0.05),
				Color = ColorSequence.new(TOXIC),
				SpreadAngle = Vector2.new(180, 180),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		SkidDust = { -- Spawn: the forefeet plough the ground
			Offset = Vector3.new(0, 0.3, -4.5),
			Props = {
				Rate = 60,
				Lifetime = NumberRange.new(0.5, 1),
				Speed = NumberRange.new(6, 12),
				Size = NumberSequence.new(0.8, 2),
				Color = ColorSequence.new(DUST),
				SpreadAngle = Vector2.new(50, 20),
				LightEmission = 0,
				Transparency = NumberSequence.new(0.5, 1),
			},
		},

		-- one-shots
		Shockwave = { -- the Special: both forefeet land
			Offset = Vector3.new(0, 0.2, -3),
			Props = {
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(34, 46),
				Size = NumberSequence.new(1.2, 0),
				Color = ColorSequence.new(TOXIC, TOXIC_DEEP),
				SpreadAngle = Vector2.new(90, 0),
				Transparency = NumberSequence.new(0.25, 1),
			},
		},
		StompDust = {
			Offset = Vector3.new(0, 0.3, -4),
			Props = {
				Lifetime = NumberRange.new(0.6, 1.2),
				Speed = NumberRange.new(8, 16),
				Size = NumberSequence.new(1, 2.6),
				Color = ColorSequence.new(DUST),
				SpreadAngle = Vector2.new(80, 80),
				LightEmission = 0,
				Transparency = NumberSequence.new(0.5, 1),
			},
		},
		TrunkSlam = { -- Attack2: where the trunk comes down
			Offset = Vector3.new(0, 0.3, -17),
			Props = {
				Lifetime = NumberRange.new(0.4, 0.8),
				Speed = NumberRange.new(10, 18),
				Size = NumberSequence.new(0.7, 0.1),
				Color = ColorSequence.new(TOXIC, DUST),
				SpreadAngle = Vector2.new(70, 70),
				Transparency = NumberSequence.new(0.2, 1),
			},
		},
		SacBurst = { -- Hit, and the Death when the sac tears off
			Bone = "hump",
			Offset = Vector3.new(1.9, 2.8, -0.8),
			Props = {
				Lifetime = NumberRange.new(0.5, 1.1),
				Speed = NumberRange.new(12, 22),
				Size = NumberSequence.new(0.5, 0.1),
				Color = ColorSequence.new(TOXIC),
				SpreadAngle = Vector2.new(70, 70),
				Acceleration = Vector3.new(0, -30, 0),
				Drag = 1,
				LightEmission = 0.6,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
	},

	Trails = {
		TuskTrail = {
			Bone = "tusk.L",
			Key = "IV",
			Props = { Lifetime = 0.22, Color = ColorSequence.new(TOXIC), Transparency = NumberSequence.new(0.3, 1) },
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Attack = { [37] = { "StompDust", 16 } },
		Attack2 = { [54] = { "TrunkSlam", 40 } },
		Hit = { [3] = { "SacBurst", 18 } },
		Death = { [56] = { "StompDust", 30 }, [60] = { "SacBurst", 70 }, [176] = { "StompDust", 60 } },
		Special = { [98] = { "Shockwave", 90 }, [99] = { "StompDust", 50 } },
		Spawn = { [168] = { "StompDust", 30 } },
	},

	-- clip -> emitter -> { first, last }. "Overdrive" is MobKit's own: it boosts lights that declare a Boost
	Windows = {
		Run = { Overdrive = { 0, 44 } },
		Attack = { TuskTrail = { 28, 44 } },
		Attack3 = { Inhale = { 8, 42 }, ToxicJet = { 50, 88 }, Overdrive = { 20, 90 } },
		Special = { Inhale = { 10, 88 }, Overdrive = { 46, 112 } },
		Spawn = { SkidDust = { 88, 124 }, Overdrive = { 124, 168 } },
	},
}
