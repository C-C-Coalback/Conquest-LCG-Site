async def fetid_haze(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_card_given_pos(planet_pos, unit_pos).get_is_unit():
            if primary_player.get_card_given_pos(planet_pos, unit_pos).check_for_a_trait(
                    "Nurgle", primary_player.etekh_trait):
                damage = primary_player.get_damage_given_pos(planet_pos, unit_pos)
                primary_player.remove_damage_from_pos(planet_pos, unit_pos, 999, healing=True)
                self.location_of_indirect = "PLANET"
                self.planet_of_indirect = planet_pos
                self.valid_targets_for_indirect = ["Army"]
                secondary_player.indirect_damage_applied = 0
                secondary_player.total_indirect_damage = damage
                primary_player.resolve_played_any_event()
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Nurgle unit.")
