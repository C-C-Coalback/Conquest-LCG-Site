async def fungal_turf(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    primary_player.summon_token_at_planet("Snotlings", int(game_update_string[1]))
    self.action_object.misc_counter = self.action_object.misc_counter - 1
    await self.send_update_message(str(self.action_object.misc_counter) + " Snotlings left to place.")
    if self.action_object.misc_counter == 0:
        self.action_cleanup()
