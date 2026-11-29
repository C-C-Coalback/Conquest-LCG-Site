async def the_flayed_mask_surprise(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                self.delete_reaction()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Cannot sacrifice that unit.")
