async def ork_kannon(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    self.queue_special_damage_begins_sound()
    self.location_of_indirect = "PLANET"
    self.valid_targets_for_indirect = ["Army", "Synapse", "Token", "Warlord"]
    self.planet_of_indirect = int(game_update_string[1])
    self.p1.total_indirect_damage = 1
    self.p2.total_indirect_damage = 1
    self.p1.indirect_damage_applied = 0
    self.p2.indirect_damage_applied = 0
    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                self.action_object.position_of_actioned_card[1])
    self.action_cleanup()
    await self.send_update_message(self.get_planet_name(self.planet_of_indirect) + " targeted for Ork Kannon")
