async def fetid_haze(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].get_is_unit():
            if primary_player.headquarters[unit_pos].check_for_a_trait("Nurgle", primary_player.etekh_trait):
                damage = primary_player.get_damage_given_pos(-2, unit_pos)
                primary_player.remove_damage_from_pos(-2, unit_pos, damage, healing=True)
                primary_player.resolve_played_any_event()
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not a Nurgle unit.")
