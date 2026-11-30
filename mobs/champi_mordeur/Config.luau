-- ChampiMordeurConfig — how the Champi Mordeur is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second. A mob met by the dozen: no light, no particle at rest.

local SPORE = Color3.fromRGB(57, 255, 20)
local SPORE_RED = Color3.fromRGB(74, 26, 122)

return {
	Fades = {
		Idle = 0.2,
		Walk = 0.12,
		Run = 0.1,
		TurnL = 0.12,
		TurnR = 0.12,
		Attack = 0.08,
		Attack2 = 0.08,
		Hit = 0.04,
		Death = 0.08,
		Spawn = 0,
	},
	Loops = { "Idle", "Walk", "Run" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Run" },
	Death = { Clip = "Death", ExtinguishAt = 70, Fade = 0.6 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	Emitters = {
		-- a puff of spores from the cap: only on a Shot or inside a Window
		Spores = {
			Bone = "chapeau",
			Props = {
				Rate = 40,
				Lifetime = NumberRange.new(0.4, 0.8),
				Speed = NumberRange.new(2, 6),
				Size = NumberSequence.new(0.22, 0),
				Color = ColorSequence.new(SPORE, SPORE_RED),
				SpreadAngle = Vector2.new(180, 180),
				Acceleration = Vector3.new(0, -6, 0),
				Transparency = NumberSequence.new(0.1, 1),
				LightEmission = 0.3,
			},
		},
		-- dirt thrown up when it corkscrews out of the ground
		Dirt = {
			Bone = "pied",
			Props = {
				Rate = 60,
				Lifetime = NumberRange.new(0.3, 0.6),
				Speed = NumberRange.new(6, 12),
				Size = NumberSequence.new(0.3, 0.1),
				Color = ColorSequence.new(Color3.fromRGB(96, 70, 44)),
				SpreadAngle = Vector2.new(50, 50),
				Acceleration = Vector3.new(0, -40, 0),
				LightEmission = 0,
				LightInfluence = 1,
			},
		},
	},

	Shots = { -- clip -> frame -> { emitter, count }
		Hit = { [2] = { "Spores", 8 } },
		Death = { [6] = { "Spores", 16 }, [42] = { "Spores", 6 } },
		Attack = { [27] = { "Spores", 5 } },
		Spawn = { [32] = { "Dirt", 14 } },
	},
	Windows = { -- clip -> emitter -> { first, last }
		Attack2 = { Spores = { 20, 42 } },
	},
}
