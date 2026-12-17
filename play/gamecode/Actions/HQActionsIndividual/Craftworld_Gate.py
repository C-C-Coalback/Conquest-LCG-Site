async def craftworld_gate(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.headquarters[unit_pos].get_is_unit():
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                primary_player.return_card_to_hand(planet_pos, unit_pos)
                self.action_cleanup()
                primary_player.reset_all_aiming_reticles_play_hq()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an army unit.")
