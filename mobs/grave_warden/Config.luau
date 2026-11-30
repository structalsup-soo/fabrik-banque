-- GraveWardenConfig — the toxic cemetery prison guard, dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second.

local TOXIC = Color3.fromRGB(138, 255, 58)
local TOXIC_DEEP = Color3.fromRGB(58, 204, 26)
local POISON_DARK = Color3.fromRGB(26, 138, 10)
local METAL = Color3.fromRGB(58, 70, 60)
local RUST = Color3.fromRGB(122, 62, 42)

return {
	Fades = {
		Idle = 0.35,
		Walk = 0.25,
		TurnL = 0.18,
		TurnR = 0.18,
		Attack = 0.12,
		Attack2 = 0.12,
		Hit = 0.06,
		Death = 0.14,
		Special = 0.16,
		Spawn = 0,
	},
	Loops = { "Idle", "Walk" },
	Locomotion = { Idle = "Idle", Move = "Walk" },
	Death = { Clip = "Death", ExtinguishAt = 70, Fade = 0.9 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	-- Outline for bosses: black thick line around the whole model
	-- Outline = { Color = Color3.new(0, 0, 0) },

	Lights = {
		{
			Name = "LeftEye",
			Bone = "head",
			Key = "GT",
			Color = TOXIC,
			Range = 14,
			Brightness = 2.8,
			Boost = 2.4,
		},
		{
			Name = "Lantern",
			Bone = "lantern",
			Key = "GT",
			Color = TOXIC,
			Range = 18,
			Brightness = 3.2,
			Boost = 2.6,
		},
	},

	Emitters = {
		-- always on: toxic miasma from the lantern
		LanternMist = {
			Bone = "lantern",
			Key = "GT",
			On = true,
			Props = {
				Rate = 8,
				Lifetime = NumberRange.new(1.2, 2.0),
				Speed = NumberRange.new(0.3, 0.8),
				Size = NumberSequence.new(0.35, 0.65),
				Color = ColorSequence.new(TOXIC, POISON_DARK),
				Acceleration = Vector3.new(0, 1.5, 0),
				SpreadAngle = Vector2.new(40, 40),
				Transparency = NumberSequence.new(0.3, 1),
				LightEmission = 0.6,
				Drag = 1.2,
			},
		},
		-- dripping poison
		PoisonDrip = {
			Bone = "lantern",
			Offset = Vector3.new(0, 0, -0.6),
			On = true,
			Props = {
				Rate = 2,
				Lifetime = NumberRange.new(0.6, 1.0),
				Speed = NumberRange.new(0.1, 0.4),
				Size = NumberSequence.new(0.12, 0.06),
				Color = ColorSequence.new(TOXIC_DEEP),
				Acceleration = Vector3.new(0, -22, 0),
				LightEmission = 0.7,
				Transparency = NumberSequence.new(0.1, 0.6),
			},
		},
		-- chain rust particles
		ChainDust = {
			Bone = "chain.2",
			On = true,
			Props = {
				Rate = 1.5,
				Lifetime = NumberRange.new(0.8, 1.4),
				Speed = NumberRange.new(0.2, 0.6),
				Size = NumberSequence.new(0.08, 0.02),
				Color = ColorSequence.new(RUST),
				Acceleration = Vector3.new(0, -8, 0),
				SpreadAngle = Vector2.new(60, 60),
				Transparency = NumberSequence.new(0.4, 1),
				LightEmission = 0,
			},
		},

		-- Attack: poison spray from lantern (a directed jet)
		PoisonSpray = {
			Bone = "lantern",
			Key = "GT",
			Offset = Vector3.new(0, 0, -0.4),
			Props = {
				Rate = 120,
				Lifetime = NumberRange.new(0.4, 0.6),
				Speed = NumberRange.new(32, 38),
				Size = NumberSequence.new(0.5, 0.2),
				Color = ColorSequence.new(TOXIC, TOXIC_DEEP),
				SpreadAngle = Vector2.new(8, 8),
				Drag = 0.6,
				Transparency = NumberSequence.new(0.1, 0.7),
				LightEmission = 0.8,
			},
		},
		-- club impact
		ClubImpact = {
			Bone = "club",
			Offset = Vector3.new(0, 0, -1.1),
			Props = {
				Lifetime = NumberRange.new(0.3, 0.6),
				Speed = NumberRange.new(8, 15),
				Size = NumberSequence.new(0.25, 0.08),
				Color = ColorSequence.new(METAL, RUST),
				SpreadAngle = Vector2.new(90, 90),
				Acceleration = Vector3.new(0, -15, 0),
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0,
			},
		},
		-- Special: toxic explosion from entire body
		ToxicExplosion = {
			Bone = "chest",
			Props = {
				Lifetime = NumberRange.new(0.8, 1.6),
				Speed = NumberRange.new(18, 28),
				Size = NumberSequence.new(0.7, 0),
				Color = ColorSequence.new(TOXIC, POISON_DARK),
				SpreadAngle = Vector2.new(180, 180),
				Drag = 2,
				Transparency = NumberSequence.new(0.2, 1),
				LightEmission = 0.9,
			},
		},
		-- explosion warning particles
		ChargeUp = {
			Bone = "chest",
			Props = {
				Lifetime = NumberRange.new(0.6, 1.0),
				Speed = NumberRange.new(5, 10),
				Size = NumberSequence.new(0.3, 0.1),
				Color = ColorSequence.new(TOXIC_DEEP, TOXIC),
				SpreadAngle = Vector2.new(120, 120),
				Drag = 3,
				Transparency = NumberSequence.new(0.3, 1),
				LightEmission = 0.7,
			},
		},
		-- death: poison escaping
		DeathCloud = {
			Bone = "chest",
			Props = {
				Lifetime = NumberRange.new(1.0, 1.8),
				Speed = NumberRange.new(4, 9),
				Size = NumberSequence.new(0.5, 0.8),
				Color = ColorSequence.new(TOXIC, POISON_DARK),
				SpreadAngle = Vector2.new(100, 100),
				Drag = 2.5,
				Transparency = NumberSequence.new(0.4, 1),
				LightEmission = 0.5,
			},
		},
		-- spawn: rising mist
		SpawnMist = {
			Bone = "hips",
			Props = {
				Lifetime = NumberRange.new(1.2, 2.0),
				Speed = NumberRange.new(3, 7),
				Size = NumberSequence.new(0.4, 0.7),
				Color = ColorSequence.new(TOXIC_DEEP, POISON_DARK),
				SpreadAngle = Vector2.new(80, 80),
				Drag = 2,
				Transparency = NumberSequence.new(0.5, 1),
				LightEmission = 0.6,
			},
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Attack = { [34] = { "ClubImpact", 24 } },
		Hit = { [4] = { "ChargeUp", 16 } },
		Death = { [12] = { "DeathCloud", 40 } },
		Special = { [88] = { "ToxicExplosion", 90 } },
		Spawn = { [80] = { "SpawnMist", 35 } },
	},

	-- clip -> emitter -> { first, last }. "Overdrive" is MobKit's own: it boosts lights that declare a Boost
	Windows = {
		Attack2 = { PoisonSpray = { 32, 44 }, Overdrive = { 28, 48 } },
		Special = { ChargeUp = { 60, 83 }, Overdrive = { 64, 110 } },
	},
}
