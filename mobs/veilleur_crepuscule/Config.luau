-- VeilleurCrepusculeConfig — how the Veilleur du Crépuscule is dressed and timed in Roblox. Read by MobKit.
-- Frames are the clips' own frames: 60 a second. A PNJ: no hits, no attack effects.

local WHITE = Color3.fromRGB(233, 244, 244) -- its eyes, the only light on it
local DUSK = Color3.fromRGB(28, 74, 76) -- the dull teal of its engraved lines
local BLACK = Color3.fromRGB(6, 6, 10)
local ASH = Color3.fromRGB(42, 42, 53)

-- black squares need LightEmission 0, or they wash out to grey
local function shard(props)
	props.LightEmission = 0
	props.LightInfluence = 0
	props.Shape = Enum.ParticleEmitterShape.Box
	return props
end

return {
	Fades = {
		Idle = 0.4,
		Idle2 = 0.4,
		Talk = 0.35,
		Wave = 0.3,
		Work = 0.4,
		Walk = 0.3,
		TurnL = 0.25,
		TurnR = 0.25,
		Spawn = 0.05,
		Death = 0.2,
	},
	Loops = { "Idle", "Talk", "Work", "Walk", "TurnL", "TurnR" },
	Locomotion = { Idle = "Idle", Move = "Walk", Fast = "Walk" },
	-- the eyes go out when the head leaves the neck
	Death = { Clip = "Death", ExtinguishAt = 112, Fade = 1.4 },

	-- relief overlay: upload the skill's assets/surface_relief.png once and paste its id here
	Surface = { Texture = "", PerTile = 8, Density = 3 },

	Lights = {
		{ Name = "Eyes", Bone = "head", Key = "EW", Color = WHITE, Range = 9, Brightness = 1.2, Boost = 2 },
	},

	Emitters = {
		-- always on: a few black squares that climb off its shoulders, as in the Twilight
		DuskDrift = {
			Bone = "chest",
			On = true,
			Props = shard({
				Rate = 5,
				Lifetime = NumberRange.new(1.6, 2.6),
				Speed = NumberRange.new(0.6, 1.4),
				SpreadAngle = Vector2.new(25, 25),
				Rotation = NumberRange.new(0, 90),
				RotSpeed = NumberRange.new(-40, 40),
				Size = NumberSequence.new({
					NumberSequenceKeypoint.new(0, 0),
					NumberSequenceKeypoint.new(0.15, 0.32),
					NumberSequenceKeypoint.new(1, 0),
				}),
				Transparency = NumberSequence.new(0.1, 1),
				Color = ColorSequence.new(BLACK, ASH),
				Acceleration = Vector3.new(0, 1.5, 0),
			}),
		},

		-- arrival: the shadow on the ground gives off squares as it peels up, then a thin ring when it stands
		ShadowPeel = {
			Bone = "root",
			Props = shard({
				Rate = 40,
				Lifetime = NumberRange.new(0.8, 1.6),
				Speed = NumberRange.new(2, 5),
				SpreadAngle = Vector2.new(70, 70),
				RotSpeed = NumberRange.new(-90, 90),
				Size = NumberSequence.new({
					NumberSequenceKeypoint.new(0, 0),
					NumberSequenceKeypoint.new(0.1, 0.5),
					NumberSequenceKeypoint.new(1, 0),
				}),
				Color = ColorSequence.new(BLACK, DUSK),
				Acceleration = Vector3.new(0, 4, 0),
				Drag = 2,
			}),
		},
		StandRing = {
			Bone = "root",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.08, 0.12),
				Speed = NumberRange.new(0, 0),
				Size = NumberSequence.new(1, 9),
				Transparency = NumberSequence.new(0.3, 1),
				Color = ColorSequence.new(WHITE),
			},
		},
		EyeWake = {
			Bone = "head",
			Key = "EW",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.2, 0.4),
				Speed = NumberRange.new(6, 12),
				Drag = 12,
				SpreadAngle = Vector2.new(180, 180),
				Size = NumberSequence.new(0.22, 0),
				Color = ColorSequence.new(WHITE),
			},
		},

		-- the end: it comes apart upward. Dark matter first, a thin white flash when the head goes, dust last
		Unmake = {
			Bone = "chest",
			Props = shard({
				Rate = 70,
				Lifetime = NumberRange.new(1.2, 2.4),
				Speed = NumberRange.new(3, 8),
				SpreadAngle = Vector2.new(35, 35),
				RotSpeed = NumberRange.new(-180, 180),
				Size = NumberSequence.new({
					NumberSequenceKeypoint.new(0, 0),
					NumberSequenceKeypoint.new(0.1, 0.6),
					NumberSequenceKeypoint.new(1, 0),
				}),
				Color = ColorSequence.new(BLACK, DUSK),
				Acceleration = Vector3.new(0, 6, 0),
				Drag = 3,
			}),
		},
		HeadFlash = {
			Bone = "neck",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.06, 0.1),
				Speed = NumberRange.new(0, 0),
				Size = NumberSequence.new(3.5, 0.4),
				Transparency = NumberSequence.new(0.2, 1),
				Color = ColorSequence.new(WHITE),
			},
		},
		HeadSparks = {
			Bone = "neck",
			Props = {
				Rate = 0,
				Lifetime = NumberRange.new(0.25, 0.5),
				Speed = NumberRange.new(45, 60),
				Drag = 14,
				SpreadAngle = Vector2.new(60, 60),
				Size = NumberSequence.new(0.25, 0),
				Color = ColorSequence.new(WHITE, DUSK),
			},
		},
		LastDust = {
			Bone = "hips",
			Props = shard({
				Rate = 0,
				Lifetime = NumberRange.new(1.5, 3),
				Speed = NumberRange.new(1, 3),
				SpreadAngle = Vector2.new(180, 180),
				Size = NumberSequence.new(0.8, 2.4),
				Transparency = NumberSequence.new(0.6, 1),
				Color = ColorSequence.new(ASH),
				Acceleration = Vector3.new(0, 2, 0),
			}),
		},
	},

	-- clip -> frame -> { emitter, count }
	Shots = {
		Spawn = {
			[96] = { "StandRing", 1 },
			[178] = { "EyeWake", 14 },
		},
		Death = {
			[106] = { "HeadFlash", 1 },
			[108] = { "HeadSparks", 18 },
			[150] = { "LastDust", 16 },
		},
	},
	-- clip -> emitter -> { first, last }
	Windows = {
		Spawn = { ShadowPeel = { 30, 96 } },
		Death = { Unmake = { 52, 150 }, Overdrive = { 20, 104 } },
	},
}
