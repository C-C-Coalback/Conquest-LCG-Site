async def unshrouded_truth(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if hand_pos not in self.action_object.misc_misc:
        self.action_object.misc_misc.append(hand_pos)
        await self.send_update_message(primary_player.name_player + " reveals a " + primary_player.cards[hand_pos])
        if len(self.action_object.misc_misc) == len(primary_player.cards):
            await self.send_update_message("Revealed everything. Ending.")
            self.action_object.misc_misc = None
            self.action_cleanup()
