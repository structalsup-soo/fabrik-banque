-- Husk04Config — how HUSK-04 is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second.

local ACID = Color3.fromRGB(156, 255, 58)
local ACID_DEEP = Color3.fromRGB(53, 122, 28)
local ALARM = Color3.fromRGB(255, 58, 46)
local SUIT = Color3.fromRGB(232, 192, 32)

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
	Death = { Clip = "Death", ExtinguishAt = 60, Fade = 0.8 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	Lights = {
		{ Name = "Visor", Bone = "head", Key = "GL", Color = ACID, Range = 12, Brightness = 2.2, Boost = 2.2 },
		{ Name = "Core", Bone = "tank", Key = "GL", Color = ACID, Range = 14, Brightness = 2.6, Boost = 2 },
		{
			Name = "Beacon",
			Bone = "head",
			Key = "GR",
			Color = ALARM,
			Range = 9,
			Brightness = 1.4,
			Blink = { Period = 40, On = 20, Low = 0.1 },
		},
	},

	Emitters = {
		-- always on
		CoreBubbles = {
			Bone = "tank",
			Key = "GL",
			On = true,
			Props = {
				Rate = 6,
				Lifetime = NumberRange.new(0.8, 1.5),
				Speed = NumberRange.new(0.5, 1.2),
				Size = NumberSequence.new(0.22, 0),
				Color = ColorSequence.new(ACID),
				Acceleration = Vector3.new(0, 3, 0),
				SpreadAngle = Vector2.new(30, 30),
				Transparency = NumberSequence.new(0.2, 1),
			},
		},
		VisorLeak = {
			Bone = "drip.A",
			On = true,
			Props = {
				Rate = 4,
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(0.2, 0.6),
				Size = NumberSequence.new(0.14, 0.05),
				Color = ColorSequence.new(ACID),
				Acceleration = Vector3.new(0, -18, 0),
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.7),
			},
		},
		GloveDrip = {
			Bone = "drip.B",
			On = true,
			Props = {
				Rate = 3,
				Lifetime = NumberRange.new(0.5, 0.9),
				Speed = NumberRange.new(0.2, 0.5),
				Size = NumberSequence.new(0.14, 0.05),
				Color = ColorSequence.new(ACID),
				Acceleration = Vector3.new(0, -18, 0),
				LightEmission = 0.5,
				Transparency = NumberSequence.new(0.1, 0.7),
			},
		},

		-- the jet: the attachment sits at the lance's mouth and points along it
		Spray = {
			Bone = "nozzle",
			Offset = Vector3.new(0.14, -1.78, -1.48),
			Orientation = Vector3.new(-140, 0, 0),
			Props = {
				Rate = 110,
				Lifetime = NumberRange.new(0.34, 0.46),
				Speed = NumberRange.new(34, 40),
				Size = NumberSequence.new(0.45, 0.2),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(5, 5),
				Drag = 0.4,
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
		-- the backhand flings what is left in the lance
		Fling = {
			Bone = "nozzle",
			Offset = Vector3.new(0.14, -1.78, -1.48),
			Orientation = Vector3.new(-140, 0, 0),
			Props = {
				Lifetime = NumberRange.new(0.3, 0.6),
				Speed = NumberRange.new(12, 20),
				Size = NumberSequence.new(0.3, 0.08),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(40, 40),
				Acceleration = Vector3.new(0, -20, 0),
				Transparency = NumberSequence.new(0.1, 0.8),
			},
		},
		Eruption = {
			Bone = "head",
			Key = "GL",
			Props = {
				Lifetime = NumberRange.new(0.5, 1.1),
				Speed = NumberRange.new(20, 30),
				Size = NumberSequence.new(0.55, 0),
				Color = ColorSequence.new(ACID, ACID_DEEP),
				SpreadAngle = Vector2.new(180, 180),
				Drag = 1.5,
			},
		},
		SuitPuff = {
			Bone = "spine",
			Props = {
				Lifetime = NumberRange.new(0.4, 0.8),
				Speed = NumberRange.new(7, 12),
				Size = NumberSequence.new(0.28, 0.08),
				Color = ColorSequence.new(SUIT, ACID),
				SpreadAngle = Vector2.new(80, 80),
				RotSpeed = NumberRange.new(-160, 160),
				Drag = 2,
				LightEmission = 0.4,
				Transparency = NumberSequence.new(0, 1),
			},
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Attack2 = { [28] = { "Fling", 18 } },
		Hit = { [3] = { "SuitPuff", 20 } },
		Death = { [10] = { "SuitPuff", 26 } },
		Special = { [86] = { "Eruption", 80 } },
		Spawn = { [70] = { "SuitPuff", 18 } },
	},

	-- clip -> emitter -> { first, last }. "Overdrive" is MobKit's own: it boosts lights that declare a Boost
	Windows = {
		Attack = { Spray = { 26, 58 }, Overdrive = { 20, 60 } },
		Attack2 = { Overdrive = { 20, 38 } },
		Special = { Overdrive = { 56, 100 } },
	},
}
