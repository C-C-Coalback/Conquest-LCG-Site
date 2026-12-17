async def for_the_tauva(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if primary_player.get_number() == game_update_string[1]:
        if primary_player.get_card_given_pos(planet_pos, unit_pos).get_is_unit():
            if primary_player.get_card_given_pos(planet_pos, unit_pos).get_attachments():
                primary_player.ready_given_pos(planet_pos, unit_pos)
                self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Unit has no attachments.")
